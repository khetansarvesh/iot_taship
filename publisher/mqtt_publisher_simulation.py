"""
IoT Lab - MQTT Publisher Simulation (Python)
ENEB341 - Introduction to IoT

This script simulates sensor data and publishes it to an MQTT broker.
Use this as an alternative to the Arduino hardware implementation.
"""

import json
import random
import time
import sys
from datetime import datetime
import paho.mqtt.client as mqtt

# MQTT Configuration
MQTT_BROKER = "your-hivemq-url.s1.eu.hivemq.cloud"  # Replace with your broker URL
MQTT_PORT = 8883  # Port for secure connection
MQTT_USERNAME = "your_username"  # Replace with your MQTT username
MQTT_PASSWORD = "your_password"  # Replace with your MQTT password
MQTT_TOPIC = "iot/lab/sensor_data"

# Simulation Configuration
DEVICE_ID = "python_simulator"
PUBLISH_INTERVAL = 5  # seconds
TEMPERATURE_RANGE = (18.0, 35.0)  # Celsius
HUMIDITY_RANGE = (30.0, 80.0)     # Percentage

class IoTSensorSimulator:
    def __init__(self):
        self.client = mqtt.Client()
        self.message_count = 0
        self.is_connected = False
        
        # Configure MQTT client
        self.client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect
        self.client.on_publish = self.on_publish
        
        # Enable TLS for secure connection
        self.client.tls_set()
        
        print("=== IoT Lab - Python MQTT Simulator ===")
        print(f"Device ID: {DEVICE_ID}")
        print(f"MQTT Broker: {MQTT_BROKER}")
        print(f"MQTT Topic: {MQTT_TOPIC}")
        print(f"Publish Interval: {PUBLISH_INTERVAL} seconds")
        print("=" * 40)

    def on_connect(self, client, userdata, flags, rc):
        """Callback for when the client receives a CONNACK response from the server."""
        if rc == 0:
            self.is_connected = True
            print("✅ Connected to MQTT broker successfully!")
            print(f"Connection result code: {rc}")
        else:
            self.is_connected = False
            print(f"❌ Failed to connect to MQTT broker. Result code: {rc}")
            self.print_connection_error(rc)

    def on_disconnect(self, client, userdata, rc):
        """Callback for when the client disconnects from the server."""
        self.is_connected = False
        if rc != 0:
            print(f"⚠️  Unexpected disconnection from MQTT broker. Code: {rc}")
        else:
            print("🔌 Disconnected from MQTT broker")

    def on_publish(self, client, userdata, mid):
        """Callback for when a message is published."""
        print(f"✅ Message {mid} published successfully")

    def print_connection_error(self, rc):
        """Print detailed error message based on connection result code."""
        error_messages = {
            1: "Connection refused - incorrect protocol version",
            2: "Connection refused - invalid client identifier",
            3: "Connection refused - server unavailable",
            4: "Connection refused - bad username or password",
            5: "Connection refused - not authorised"
        }
        if rc in error_messages:
            print(f"Error details: {error_messages[rc]}")

    def generate_sensor_data(self):
        """Generate realistic sensor data with some variation."""
        # Add some realistic variation and occasional spikes
        base_temp = random.uniform(*TEMPERATURE_RANGE)
        base_humidity = random.uniform(*HUMIDITY_RANGE)
        
        # Add small random variations
        temp_variation = random.uniform(-0.5, 0.5)
        humidity_variation = random.uniform(-2.0, 2.0)
        
        temperature = round(base_temp + temp_variation, 2)
        humidity = round(base_humidity + humidity_variation, 2)
        
        # Ensure values stay within realistic bounds
        temperature = max(min(temperature, 50.0), -10.0)
        humidity = max(min(humidity, 100.0), 0.0)
        
        return temperature, humidity

    def create_message_payload(self, temperature, humidity):
        """Create JSON payload for MQTT message."""
        payload = {
            "device_id": DEVICE_ID,
            "timestamp": int(time.time() * 1000),  # Unix timestamp in milliseconds
            "message_id": self.message_count,
            "temperature": temperature,
            "humidity": humidity,
            "unit_temp": "°C",
            "unit_humidity": "%",
            "simulation": True,
            "datetime": datetime.now().isoformat()
        }
        self.message_count += 1
        return json.dumps(payload, indent=2)

    def publish_sensor_data(self):
        """Generate and publish sensor data."""
        if not self.is_connected:
            print("❌ Cannot publish - not connected to MQTT broker")
            return False

        try:
            # Generate sensor data
            temperature, humidity = self.generate_sensor_data()
            
            # Create JSON payload
            payload = self.create_message_payload(temperature, humidity)
            
            # Publish to MQTT topic
            result = self.client.publish(MQTT_TOPIC, payload, qos=1)
            
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print("\n=== Data Published Successfully ===")
                print(f"📡 Topic: {MQTT_TOPIC}")
                print(f"🌡️  Temperature: {temperature}°C")
                print(f"💧 Humidity: {humidity}%")
                print(f"📝 Message ID: {self.message_count - 1}")
                print(f"⏰ Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print("=" * 35)
                return True
            else:
                print(f"❌ Failed to publish message. Error code: {result.rc}")
                return False
                
        except Exception as e:
            print(f"❌ Error publishing sensor data: {str(e)}")
            return False

    def connect_to_broker(self):
        """Connect to the MQTT broker."""
        try:
            print(f"🔌 Connecting to MQTT broker: {MQTT_BROKER}:{MQTT_PORT}")
            self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
            self.client.loop_start()  # Start the network loop in a separate thread
            
            # Wait for connection
            timeout = 10  # seconds
            start_time = time.time()
            while not self.is_connected and (time.time() - start_time) < timeout:
                time.sleep(0.1)
            
            if self.is_connected:
                return True
            else:
                print(f"❌ Connection timeout after {timeout} seconds")
                return False
                
        except Exception as e:
            print(f"❌ Error connecting to MQTT broker: {str(e)}")
            return False

    def disconnect_from_broker(self):
        """Disconnect from the MQTT broker."""
        try:
            self.client.loop_stop()
            self.client.disconnect()
            print("👋 Disconnected from MQTT broker")
        except Exception as e:
            print(f"❌ Error disconnecting: {str(e)}")

    def run_simulation(self):
        """Main simulation loop."""
        if not self.connect_to_broker():
            print("❌ Failed to connect to MQTT broker. Please check your configuration.")
            return

        try:
            print(f"\n🚀 Starting sensor data simulation...")
            print(f"📊 Publishing data every {PUBLISH_INTERVAL} seconds")
            print("Press Ctrl+C to stop the simulation\n")
            
            while True:
                success = self.publish_sensor_data()
                if not success:
                    print("⚠️  Failed to publish data, retrying in next interval...")
                
                time.sleep(PUBLISH_INTERVAL)
                
        except KeyboardInterrupt:
            print("\n🛑 Simulation stopped by user")
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}")
        finally:
            self.disconnect_from_broker()

def main():
    """Main function to run the IoT sensor simulator."""
    # Check if configuration is updated
    if MQTT_BROKER == "your-hivemq-url.s1.eu.hivemq.cloud":
        print("⚠️  WARNING: Please update the MQTT configuration before running!")
        print("Edit the following variables in this script:")
        print("- MQTT_BROKER")
        print("- MQTT_USERNAME") 
        print("- MQTT_PASSWORD")
        print("\nExample configuration:")
        print('MQTT_BROKER = "abc123def456.s1.eu.hivemq.cloud"')
        print('MQTT_USERNAME = "your_username"')
        print('MQTT_PASSWORD = "your_password"')
        return

    # Create and run simulator
    simulator = IoTSensorSimulator()
    simulator.run_simulation()

if __name__ == "__main__":
    main()

"""
Installation and Usage Instructions:

1. Install required Python packages:
   pip install paho-mqtt

2. Update MQTT configuration:
   - Replace MQTT_BROKER with your HiveMQ broker URL
   - Replace MQTT_USERNAME and MQTT_PASSWORD with your credentials

3. Run the simulation:
   python mqtt_publisher_simulation.py

4. The script will:
   - Connect to the MQTT broker
   - Generate realistic temperature and humidity data
   - Publish data every 5 seconds
   - Display status messages and published data
   - Run until stopped with Ctrl+C

5. Use this in conjunction with the Python subscriber to test the complete system.

Note: This simulation generates realistic sensor data with variations to mimic
real sensor behavior. The data includes occasional variations and stays within
realistic temperature and humidity ranges.
"""