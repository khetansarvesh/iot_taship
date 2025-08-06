# TA Notes and Evaluation Guide
**Course:** ENEB341 - Introduction to IoT  
**Lab:** IoT Sensor Data Collection and MQTT Communication  

## Common Student Issues and Troubleshooting

### 1. MQTT Connection Problems

**Issue:** "Failed to connect to MQTT broker"
- **Cause:** Incorrect credentials, network restrictions, or broker configuration
- **Solutions:**
  - Verify HiveMQ credentials are correctly copied (no extra spaces)
  - Check if institution firewall blocks port 8883
  - Test connection using MQTT Explorer first
  - Provide alternative broker credentials if needed
  - Ensure TLS/SSL is properly configured

**Issue:** "Connection timeout"
- **Cause:** Network latency or broker overload
- **Solutions:**
  - Increase connection timeout in code
  - Try alternative MQTT broker
  - Check internet connectivity
  - Use port 1883 (non-SSL) if permitted by network

### 2. Hardware-Related Issues

**Issue:** "Failed to read from DHT sensor"
- **Cause:** Wiring errors, faulty sensor, or insufficient power
- **Solutions:**
  - Check all connections match wiring diagram
  - Verify sensor is DHT22 (not DHT11)
  - Add 10kΩ pull-up resistor between VCC and DATA
  - Try different GPIO pin
  - Replace sensor if readings remain NaN

**Issue:** "WiFi connection failed"
- **Cause:** Incorrect credentials or network compatibility
- **Solutions:**
  - Ensure using 2.4GHz network (ESP32 doesn't support 5GHz)
  - Check for special characters in WiFi password
  - Try mobile hotspot as alternative
  - Verify ESP32 is within range of access point

### 3. Python Environment Issues

**Issue:** "ModuleNotFoundError: No module named 'paho'"
- **Cause:** Missing Python packages
- **Solutions:**
  - Run: `pip install paho-mqtt pandas plotly streamlit`
  - Check if using correct Python environment
  - Use `pip3` instead of `pip` on some systems
  - Consider using virtual environment

**Issue:** "Streamlit app won't start"
- **Cause:** Port conflicts or missing dependencies
- **Solutions:**
  - Try different port: `streamlit run app.py --server.port 8502`
  - Check if another Streamlit app is running
  - Restart terminal/command prompt
  - Clear Streamlit cache: `streamlit cache clear`

### 4. Data Visualization Problems

**Issue:** "No data appearing in charts"
- **Cause:** MQTT messages not being received or parsed correctly
- **Solutions:**
  - Check MQTT topic names match exactly
  - Verify JSON message format
  - Use MQTT Explorer to monitor messages
  - Add debug print statements in subscriber code
  - Check firewall isn't blocking incoming data

**Issue:** "Charts not updating"
- **Cause:** Auto-refresh not working properly
- **Solutions:**
  - Manually refresh browser
  - Check browser console for JavaScript errors
  - Restart Streamlit application
  - Clear browser cache

## Extension Ideas for Early Finishers

### Beginner Extensions (15-30 minutes)
1. **Add More Sensors:** Integrate light sensor (LDR) or temperature sensor (DS18B20)
2. **Data Logging:** Save sensor data to CSV file with timestamps
3. **Alert System:** Add email notifications when temperature exceeds threshold
4. **Device Status:** Add device uptime and battery level monitoring

### Intermediate Extensions (30-60 minutes)
1. **Multiple Devices:** Support data from multiple ESP32 devices with different topics
2. **Data Analytics:** Calculate moving averages, trend analysis, and predictions
3. **Custom Dashboard:** Create additional charts (histograms, box plots, gauge charts)
4. **Data Export:** Add functionality to export data in different formats (JSON, Excel)

### Advanced Extensions (60+ minutes)
1. **Database Integration:** Store data in SQLite or MongoDB
2. **REST API:** Create Flask API to serve sensor data
3. **Machine Learning:** Implement anomaly detection for sensor readings
4. **IoT Security:** Add message encryption and device authentication

## 10-Point Evaluation Rubric

### Technical Implementation (4 points)

| Criteria | Excellent (4) | Good (3) | Satisfactory (2) | Needs Improvement (1) | Poor (0) |
|----------|---------------|----------|------------------|----------------------|----------|
| **MQTT Publisher** | Publisher works flawlessly, sends well-formatted JSON data consistently | Publisher works with minor issues, good data format | Publisher works intermittently, acceptable data format | Publisher has significant issues, poor data formatting | Publisher doesn't work or missing |
| **MQTT Subscriber** | Subscriber receives all messages, perfect data parsing and storage | Subscriber works well, minor parsing issues | Subscriber works but misses some messages | Subscriber has connection issues, frequent errors | Subscriber doesn't work or missing |

### Data Visualization (2 points)

| Criteria | Excellent (2) | Good (1.5) | Satisfactory (1) | Needs Improvement (0.5) | Poor (0) |
|----------|---------------|------------|------------------|-------------------------|---------|
| **Visualization Quality** | Beautiful, interactive charts with proper labels and real-time updates | Good charts with minor formatting issues | Basic charts that display data correctly | Charts display but have formatting problems | No working visualization |

### System Integration (2 points)

| Criteria | Excellent (2) | Good (1.5) | Satisfactory (1) | Needs Improvement (0.5) | Poor (0) |
|----------|---------------|------------|------------------|-------------------------|---------|
| **End-to-End Functionality** | Complete system works seamlessly from sensor to visualization | System works with minor integration issues | Basic system functionality demonstrated | System partially working, some components failing | System doesn't work as integrated solution |

### Code Quality and Documentation (1 point)

| Criteria | Excellent (1) | Good (0.75) | Satisfactory (0.5) | Needs Improvement (0.25) | Poor (0) |
|----------|---------------|-------------|-------------------|--------------------------|---------|
| **Code Organization** | Clean, well-commented code with proper error handling | Good code structure with adequate comments | Acceptable code with basic comments | Poor organization, minimal comments | Messy code, no documentation |

### Student Reflection (1 point)

| Criteria | Excellent (1) | Good (0.75) | Satisfactory (0.5) | Needs Improvement (0.25) | Poor (0) |
|----------|---------------|-------------|-------------------|--------------------------|---------|
| **Reflection Quality** | Thoughtful answers showing deep understanding and real-world connections | Good insights with some real-world applications | Basic answers covering main concepts | Minimal effort, surface-level responses | No reflection submitted or very poor quality |

## Grading Guidelines

### Grade Distribution Expectations:
- **A (9-10 points):** Exceptional work with extensions or creative improvements
- **B (7-8 points):** Complete lab with good technical implementation
- **C (5-6 points):** Basic requirements met with acceptable quality
- **D (3-4 points):** Partial implementation with significant issues
- **F (0-2 points):** Major components missing or non-functional

### Common Deductions:
- **Late submission:** -1 point per day late
- **Missing screenshots:** -0.5 points
- **Incomplete reflection:** -0.5 points
- **Code without comments:** -0.5 points
- **Non-functional components:** -1 to -2 points depending on severity

## Assessment Notes

### What to Look For:
- **Understanding:** Can student explain MQTT publish-subscribe model?
- **Problem-solving:** How do they approach debugging issues?
- **Integration:** Do they understand how components connect?
- **Creativity:** Any unique improvements or extensions?

### Red Flags:
- Code that clearly wasn't written by student
- No evidence of actual testing (missing screenshots)
- Reflection answers that don't match their implementation
- Multiple identical submissions (possible copying)

### Bonus Considerations (+0.5 to +1 point):
- Creative visualizations or dashboard improvements
- Additional sensors or data sources
- Excellent troubleshooting documentation
- Helping other students effectively
- Demonstrating security awareness

## Post-Lab Discussion Points

### Key Concepts to Reinforce:
1. **MQTT Architecture:** Broker, publisher, subscriber roles
2. **IoT Data Flow:** Sensor → Processing → Transmission → Visualization
3. **Real-world Applications:** Industrial monitoring, smart homes, agriculture
4. **Scalability Considerations:** What happens with 1000 devices?
5. **Security Implications:** Authentication, encryption, device management

### Questions for Class Discussion:
1. "What are the advantages of MQTT over HTTP for IoT applications?"
2. "How would you handle network interruptions in a real IoT system?"
3. "What security concerns should we consider with IoT sensor networks?"
4. "How could this system be scaled to handle hundreds of sensors?"