/*
 * IoT Lab - MQTT Publisher (Arduino/ESP32)
 * ENEB341 - Introduction to IoT
 * 
 * This code reads temperature and humidity from a DHT22 sensor
 * and publishes the data to an MQTT broker every 5 seconds.
 */

#include <WiFi.h>        // For ESP32, use <ESP8266WiFi.h> for ESP8266
#include <PubSubClient.h>
#include <DHT.h>
#include <ArduinoJson.h>

// WiFi Configuration
const char* ssid = "YOUR_WIFI_SSID";           // Replace with your WiFi SSID
const char* password = "YOUR_WIFI_PASSWORD";   // Replace with your WiFi password

// MQTT Configuration
const char* mqtt_server = "YOUR_HIVEMQ_URL";   // Replace with your MQTT broker URL
const int mqtt_port = 8883;                    // Port for secure connection
const char* mqtt_username = "YOUR_USERNAME";   // Replace with your MQTT username
const char* mqtt_password = "YOUR_PASSWORD";   // Replace with your MQTT password
const char* topic = "iot/lab/sensor_data";     // MQTT topic for publishing

// Sensor Configuration
#define DHT_PIN 4        // GPIO pin connected to DHT22 data pin
#define DHT_TYPE DHT22   // DHT22 sensor type
DHT dht(DHT_PIN, DHT_TYPE);

// Client objects
WiFiClient espClient;
PubSubClient client(espClient);

// Variables
unsigned long lastMsg = 0;
const long interval = 5000;  // Publish interval in milliseconds
int messageCount = 0;

void setup() {
  Serial.begin(115200);
  delay(1000);
  
  Serial.println("=== IoT Lab - MQTT Publisher ===");
  
  // Initialize DHT sensor
  dht.begin();
  Serial.println("DHT22 sensor initialized");
  
  // Connect to WiFi
  setup_wifi();
  
  // Configure MQTT client
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback(callback);
  
  Serial.println("Setup completed successfully!");
}

void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Connecting to WiFi: ");
  Serial.println(ssid);

  WiFi.begin(ssid, password);

  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println();
    Serial.println("WiFi connected successfully!");
    Serial.print("IP address: ");
    Serial.println(WiFi.localIP());
    Serial.print("Signal strength (RSSI): ");
    Serial.print(WiFi.RSSI());
    Serial.println(" dBm");
  } else {
    Serial.println();
    Serial.println("Failed to connect to WiFi!");
    Serial.println("Please check your credentials and try again.");
  }
}

void callback(char* topic, byte* payload, unsigned int length) {
  // Handle incoming MQTT messages (if needed for future extensions)
  Serial.print("Message arrived on topic: ");
  Serial.println(topic);
}

void reconnect() {
  // Loop until we're reconnected to MQTT broker
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    
    // Create a random client ID
    String clientId = "ESP32Client-";
    clientId += String(random(0xffff), HEX);
    
    // Attempt to connect
    if (client.connect(clientId.c_str(), mqtt_username, mqtt_password)) {
      Serial.println("connected!");
      Serial.print("Client ID: ");
      Serial.println(clientId);
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" retrying in 5 seconds");
      delay(5000);
    }
  }
}

void publishSensorData() {
  // Read sensor data
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();
  
  // Check if readings are valid
  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("Failed to read from DHT sensor!");
    return;
  }
  
  // Create JSON payload
  StaticJsonDocument<200> doc;
  doc["device_id"] = "esp32_lab_device";
  doc["timestamp"] = millis();
  doc["message_id"] = messageCount++;
  doc["temperature"] = round(temperature * 100.0) / 100.0;  // Round to 2 decimal places
  doc["humidity"] = round(humidity * 100.0) / 100.0;
  doc["unit_temp"] = "°C";
  doc["unit_humidity"] = "%";
  
  // Convert JSON to string
  String jsonString;
  serializeJson(doc, jsonString);
  
  // Publish to MQTT topic
  if (client.publish(topic, jsonString.c_str())) {
    Serial.println("=== Data Published Successfully ===");
    Serial.print("Topic: ");
    Serial.println(topic);
    Serial.print("Message: ");
    Serial.println(jsonString);
    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.println("°C");
    Serial.print("Humidity: ");
    Serial.print(humidity);
    Serial.println("%");
    Serial.println("=====================================");
  } else {
    Serial.println("Failed to publish message!");
  }
}

void loop() {
  // Ensure WiFi connection
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi connection lost! Attempting to reconnect...");
    setup_wifi();
  }
  
  // Ensure MQTT connection
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  // Publish sensor data at specified interval
  unsigned long now = millis();
  if (now - lastMsg > interval) {
    lastMsg = now;
    publishSensorData();
  }
  
  // Small delay to prevent overwhelming the system
  delay(100);
}

/*
 * Installation Instructions:
 * 
 * 1. Install required libraries in Arduino IDE:
 *    - WiFi (built-in for ESP32)
 *    - PubSubClient by Nick O'Leary
 *    - DHT sensor library by Adafruit
 *    - ArduinoJson by Benoit Blanchon
 * 
 * 2. Update configuration variables:
 *    - WiFi credentials (ssid, password)
 *    - MQTT broker details (server, username, password)
 * 
 * 3. Hardware connections for DHT22:
 *    - VCC to 3.3V or 5V
 *    - GND to GND
 *    - DATA to GPIO 4 (or change DHT_PIN accordingly)
 *    - Add 10kΩ pull-up resistor between VCC and DATA pins
 * 
 * 4. Select correct board and port in Arduino IDE
 * 5. Upload the code and open Serial Monitor (115200 baud)
 */