# Lab Exercise: IoT Sensor Data Collection and MQTT Communication

**Course:** ENEB341 - Introduction to IoT  
**Duration:** 3 hours  
**Lab Type:** Hands-on Implementation

## Learning Objectives

By the end of this lab, students will be able to:

1. **Configure and implement MQTT-based communication** for IoT sensor data transmission using publish-subscribe messaging patterns
2. **Develop Python applications** to subscribe to MQTT topics and visualize real-time IoT data streams using interactive plots

## Required Materials and Software

### Hardware (Choose One Option):
- **Option A:** Arduino Uno + DHT22 temperature/humidity sensor + breadboard + jumper wires
- **Option B:** ESP32 development board + DHT22 sensor
- **Option C:** Simulation using Python (no hardware required)

### Software Requirements:
- Arduino IDE (for hardware options) or Python 3.8+
- MQTT Broker: HiveMQ Cloud (free tier) or local Mosquitto broker
- Python libraries: `paho-mqtt`, `pandas`, `plotly`, `streamlit`
- Text editor or IDE (VS Code recommended)






#### MQTT Broker Setup -- HiveMQ Cloud Details
1. Create instructor account at [HiveMQ Cloud](https://www.hivemq.com/cloud/)
2. Set up cluster with following settings:
   - Cluster name: `eneb341-iot-lab`
   - Region: Choose closest to your location
   - Plan: Free tier (sufficient for class)
3. Create shared credentials for students:
   - Username pattern: `student_01`, `student_02`, etc.
   - Generate strong passwords
   - Set appropriate ACL (Access Control List) permissions









## Part 0 : Environment Setup (15 minutes)

1. **Install Required Python Libraries:**
```bash
# Linux/Mac
chmod +x setup_environment.sh
./setup_environment.sh

# Windows
setup_environment.bat
```

```bash
# Arduino IDE Libraries (install via Library Manager):
- WiFi (built-in for ESP32)
- PubSubClient by Nick O'Leary  
- DHT sensor library by Adafruit
- ArduinoJson by Benoit Blanchon
```

2. **MQTT Broker Setup:**
   - Create a free account at [HiveMQ Cloud](https://www.hivemq.com/cloud/)
   - Note down your broker URL, port, username, and password

3. **Arduino IDE user account for library downloads**

4. **Hardware Setup (if using physical components):**
   - Connect DHT22 sensor to Arduino/ESP32
   - Verify USB connection and driver installation

## Part 1: MQTT Publisher Setup (45 minutes)

#### Step 1: Pusblish Data

**Hardware Path (Arduino/ESP32):**
1. **Circuit Assembly** (15 minutes)
   - Connect DHT22 to ESP32 following wiring diagram
   - Add pull-up resistor between VCC and data pin
   - Verify connections with multimeter if available
   - Open Arduino IDE and install required libraries:
    - WiFi library (built-in)
    - PubSubClient library
    - DHT sensor library

2. **Code Configuration** (15 minutes)
   - Load provided Arduino sketch
   - Update WiFi credentials (SSID/password)
   - Configure MQTT broker settings
   - Set unique device ID for each group

3. **Upload and Test** (15 minutes)
   - Compile and upload code to ESP32
   - Monitor Serial output for connection status
   - Verify sensor readings are reasonable
   - Confirm MQTT messages are being sent

**Software Path (Python Simulation):**
1. **Script Configuration** (10 minutes)
   - Update MQTT broker credentials in simulation script
   - Set unique device ID for each student
   - Adjust simulation parameters if desired

2. **Execution and Verification** (10 minutes)
   - Run Python publisher simulation script
   - Monitor console output for successful connections
   - Verify realistic sensor data generation



#### Step 2: Verify Data Publishing
1. Use MQTT client (like MQTT Explorer) to connect to your broker
2. Subscribe to your sensor topic (e.g., `iot/lab/sensor_data`)
3. Confirm data is being published every 5 seconds



**Expected Output:** JSON messages containing temperature and humidity data












## Part 2: Create Python MQTT Subscriber (30 mintues)
- Implement Python MQTT subscriber using paho-mqtt
- Configure connection to same broker as publisher
- Subscribe to the correct sensor data topic
- Test message reception and JSON parsing

## Part 3 : Data Management (30 minutes)
- Create pandas DataFrame for data storage
- Implement data cleaning and validation
- Add timestamp handling for received messages
- Test data persistence and retrieval

## Part 4 : Real-time Data Visualization (30 minutes)
- Create a real time live Streamlit web application for sensor data visualization
- Implement real-time plotting using Plotly
- Display Graphs that update every 5 seconds:
   - Current sensor readings
   - Historical data trends (line charts)
   - Basic statistics (average, min, max)
- Test auto-refresh functionality
- Console logs showing successful MQTT message reception

## Part 5 : Test End-to-End System (15 minutes)
- Start your MQTT publisher (Arduino or Python simulation) and subscriber simultaneously
- Run the Streamlit visualization app
- Observe real-time data updates in the web interface

## Part 6 : Documentations (15 minutes)
- Capture screenshots of working system
   - Arduino Serial Monitor output
   - MQTT broker message logs
   - Streamlit dashboard with live data
- Document configuration settings used
- Note any modifications made to provided code
- Complete reflection questions
- Document any issues encountered and solutions applied


























## Troubleshooting Guide

**Common Issues:**
- **WiFi Connection Failed:** Check SSID/password, ensure 2.4GHz network
- **MQTT Connection Timeout:** Verify broker credentials and network connectivity
- **Sensor Reading Errors:** Check wiring connections and sensor power supply
- **Python Import Errors:** Ensure all required libraries are installed correctly

## Student Reflection Component (5 minutes)
Please take a moment to reflect on your lab experience by answering the following questions:
1. **Key Learning:** What was the most important concept you learned in this lab about IoT communication protocols?
2. **Problem-Solving:** What challenges did you encounter during the implementation, and what strategies did you use to overcome them?
3. **Real-World Applications:** How do you see this MQTT-based sensor communication applying to real-world IoT systems? Provide at least one specific example.
4. **Technical Insights:** What surprised you most about the publish-subscribe messaging pattern compared to traditional request-response communication?
5. **Future Learning:** What aspects of IoT development would you like to explore further after completing this lab?

## Submission Requirements

Submit a single ZIP file containing:
1. Your Arduino sketch OR Python publisher script
2. Python subscriber and visualization code
3. Screenshots of working system
4. Completed reflection questions (PDF or text file)
5. Brief documentation of any modifications made to provided code

**Submission Deadline:** 

---

*Lab developed for ENEB341 - Introduction to IoT*  
*Estimated completion time: 3 hours*