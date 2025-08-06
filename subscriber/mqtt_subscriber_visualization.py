"""
IoT Lab - MQTT Subscriber and Data Visualization
ENEB341 - Introduction to IoT

This script subscribes to MQTT sensor data and provides real-time visualization
using Streamlit and Plotly.

Run this script with: streamlit run mqtt_subscriber_visualization.py
"""

import json
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import streamlit as st
import paho.mqtt.client as mqtt
import threading
import time
from datetime import datetime, timedelta
import queue

# MQTT Configuration
MQTT_BROKER = "your-hivemq-url.s1.eu.hivemq.cloud"  # Replace with your broker URL
MQTT_PORT = 8883
MQTT_USERNAME = "your_username"  # Replace with your credentials
MQTT_PASSWORD = "your_password"
MQTT_TOPIC = "iot/lab/sensor_data"

class MQTTSubscriber:
    """Handles MQTT subscription and data collection."""
    
    def __init__(self):
        self.client = mqtt.Client()
        self.data_queue = queue.Queue()
        self.is_connected = False
        self.message_count = 0
        
        # Configure MQTT client
        self.client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
        self.client.tls_set()

    def on_connect(self, client, userdata, flags, rc):
        """Callback for successful MQTT connection."""
        if rc == 0:
            self.is_connected = True
            client.subscribe(MQTT_TOPIC, qos=1)
            st.success(f"✅ Connected to MQTT broker and subscribed to {MQTT_TOPIC}")
        else:
            self.is_connected = False
            st.error(f"❌ Failed to connect to MQTT broker. Code: {rc}")

    def on_message(self, client, userdata, msg):
        """Callback for received MQTT messages."""
        try:
            # Decode and parse JSON message
            message = msg.payload.decode('utf-8')
            data = json.loads(message)
            
            # Add timestamp for plotting
            data['received_at'] = datetime.now()
            
            # Put data in queue for main thread
            self.data_queue.put(data)
            self.message_count += 1
            
        except json.JSONDecodeError:
            st.warning("⚠️ Received invalid JSON message")
        except Exception as e:
            st.error(f"❌ Error processing message: {str(e)}")

    def on_disconnect(self, client, userdata, rc):
        """Callback for MQTT disconnection."""
        self.is_connected = False
        if rc != 0:
            st.warning("⚠️ Unexpected disconnection from MQTT broker")

    def connect(self):
        """Connect to MQTT broker."""
        try:
            self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
            self.client.loop_start()
            return True
        except Exception as e:
            st.error(f"❌ Error connecting to MQTT broker: {str(e)}")
            return False

    def disconnect(self):
        """Disconnect from MQTT broker."""
        self.client.loop_stop()
        self.client.disconnect()

class DataManager:
    """Manages sensor data storage and retrieval."""
    
    def __init__(self):
        self.data = pd.DataFrame()
        self.max_records = 1000  # Limit memory usage
        
    def add_data(self, new_data):
        """Add new sensor data to the DataFrame."""
        try:
            # Convert to DataFrame row
            row_data = {
                'timestamp': new_data.get('timestamp', int(time.time() * 1000)),
                'device_id': new_data.get('device_id', 'unknown'),
                'temperature': float(new_data.get('temperature', 0)),
                'humidity': float(new_data.get('humidity', 0)),
                'message_id': new_data.get('message_id', 0),
                'received_at': new_data.get('received_at', datetime.now())
            }
            
            # Create new DataFrame with single row
            new_row = pd.DataFrame([row_data])
            
            # Concatenate with existing data
            self.data = pd.concat([self.data, new_row], ignore_index=True)
            
            # Keep only recent records to manage memory
            if len(self.data) > self.max_records:
                self.data = self.data.tail(self.max_records).reset_index(drop=True)
                
            return True
            
        except Exception as e:
            st.error(f"❌ Error adding data: {str(e)}")
            return False
    
    def get_recent_data(self, minutes=30):
        """Get data from the last N minutes."""
        if self.data.empty:
            return pd.DataFrame()
        
        cutoff_time = datetime.now() - timedelta(minutes=minutes)
        recent_data = self.data[self.data['received_at'] >= cutoff_time]
        return recent_data.copy()
    
    def get_statistics(self):
        """Calculate basic statistics for the data."""
        if self.data.empty:
            return None
        
        recent_data = self.get_recent_data(30)  # Last 30 minutes
        
        if recent_data.empty:
            return None
        
        stats = {
            'total_messages': len(recent_data),
            'temperature': {
                'current': recent_data['temperature'].iloc[-1] if not recent_data.empty else 0,
                'avg': recent_data['temperature'].mean(),
                'min': recent_data['temperature'].min(),
                'max': recent_data['temperature'].max(),
                'std': recent_data['temperature'].std()
            },
            'humidity': {
                'current': recent_data['humidity'].iloc[-1] if not recent_data.empty else 0,
                'avg': recent_data['humidity'].mean(),
                'min': recent_data['humidity'].min(),
                'max': recent_data['humidity'].max(),
                'std': recent_data['humidity'].std()
            },
            'last_update': recent_data['received_at'].iloc[-1] if not recent_data.empty else None
        }
        
        return stats

def create_temperature_humidity_plot(data):
    """Create combined temperature and humidity plot."""
    if data.empty:
        return go.Figure().add_annotation(
            text="No data available", 
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False
        )
    
    # Create subplot with secondary y-axis
    fig = make_subplots(
        rows=1, cols=1,
        specs=[[{"secondary_y": True}]],
        subplot_titles=["Real-time Sensor Data"]
    )
    
    # Add temperature trace
    fig.add_trace(
        go.Scatter(
            x=data['received_at'],
            y=data['temperature'],
            mode='lines+markers',
            name='Temperature (°C)',
            line=dict(color='red', width=2),
            marker=dict(size=4)
        ),
        secondary_y=False,
    )
    
    # Add humidity trace
    fig.add_trace(
        go.Scatter(
            x=data['received_at'],
            y=data['humidity'],
            mode='lines+markers',
            name='Humidity (%)',
            line=dict(color='blue', width=2),
            marker=dict(size=4)
        ),
        secondary_y=True,
    )
    
    # Update layout
    fig.update_xaxes(title_text="Time")
    fig.update_yaxes(title_text="Temperature (°C)", secondary_y=False)
    fig.update_yaxes(title_text="Humidity (%)", secondary_y=True)
    
    fig.update_layout(
        title="IoT Sensor Data - Real-time Monitoring",
        hovermode='x unified',
        height=400
    )
    
    return fig

def create_statistics_cards(stats):
    """Create metric cards for current statistics."""
    if not stats:
        st.info("📊 No data available for statistics")
        return
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🌡️ Current Temperature",
            value=f"{stats['temperature']['current']:.1f}°C",
            delta=f"Avg: {stats['temperature']['avg']:.1f}°C"
        )
    
    with col2:
        st.metric(
            label="💧 Current Humidity", 
            value=f"{stats['humidity']['current']:.1f}%",
            delta=f"Avg: {stats['humidity']['avg']:.1f}%"
        )
    
    with col3:
        st.metric(
            label="📊 Total Messages",
            value=stats['total_messages']
        )
    
    with col4:
        if stats['last_update']:
            time_diff = datetime.now() - stats['last_update']
            seconds_ago = int(time_diff.total_seconds())
            st.metric(
                label="⏰ Last Update",
                value=f"{seconds_ago}s ago"
            )

def main():
    """Main Streamlit application."""
    
    # Page configuration
    st.set_page_config(
        page_title="IoT Lab - MQTT Data Visualization",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("📊 IoT Lab - Real-time Sensor Data Visualization")
    st.markdown("**ENEB341 - Introduction to IoT**")
    
    # Check configuration
    if MQTT_BROKER == "your-hivemq-url.s1.eu.hivemq.cloud":
        st.error("⚠️ Please update the MQTT configuration in the script before running!")
        st.code("""
        # Update these variables in the script:
        MQTT_BROKER = "your-actual-broker-url.s1.eu.hivemq.cloud"
        MQTT_USERNAME = "your_username"
        MQTT_PASSWORD = "your_password"
        """)
        st.stop()
    
    # Initialize session state
    if 'mqtt_subscriber' not in st.session_state:
        st.session_state.mqtt_subscriber = MQTTSubscriber()
        st.session_state.data_manager = DataManager()
        st.session_state.connected = False
    
    # Sidebar controls
    with st.sidebar:
        st.header("🔧 Controls")
        
        # Connection status
        if st.session_state.connected:
            st.success("✅ Connected to MQTT Broker")
            if st.button("🔌 Disconnect", type="secondary"):
                st.session_state.mqtt_subscriber.disconnect()
                st.session_state.connected = False
                st.rerun()
        else:
            st.error("❌ Not Connected")
            if st.button("🔌 Connect to MQTT Broker", type="primary"):
                if st.session_state.mqtt_subscriber.connect():
                    st.session_state.connected = True
                    st.rerun()
        
        st.divider()
        
        # Configuration display
        st.subheader("📡 MQTT Configuration")
        st.text(f"Broker: {MQTT_BROKER}")
        st.text(f"Topic: {MQTT_TOPIC}")
        st.text(f"Port: {MQTT_PORT}")
        
        st.divider()
        
        # Data management
        st.subheader("📊 Data Management")
        data_count = len(st.session_state.data_manager.data)
        st.text(f"Total Records: {data_count}")
        
        if st.button("🗑️ Clear Data"):
            st.session_state.data_manager.data = pd.DataFrame()
            st.success("Data cleared!")
            st.rerun()
    
    # Main content area
    if not st.session_state.connected:
        st.info("👆 Please connect to the MQTT broker using the sidebar controls to start receiving data.")
        return
    
    # Process new MQTT messages
    new_messages = 0
    while not st.session_state.mqtt_subscriber.data_queue.empty():
        try:
            data = st.session_state.mqtt_subscriber.data_queue.get_nowait()
            st.session_state.data_manager.add_data(data)
            new_messages += 1
        except queue.Empty:
            break
    
    # Display statistics
    stats = st.session_state.data_manager.get_statistics()
    create_statistics_cards(stats)
    
    # Display real-time plot
    st.subheader("📈 Real-time Data Visualization")
    recent_data = st.session_state.data_manager.get_recent_data(30)  # Last 30 minutes
    
    if not recent_data.empty:
        fig = create_temperature_humidity_plot(recent_data)
        st.plotly_chart(fig, use_container_width=True)
        
        # Data table
        with st.expander("📋 Recent Data Table"):
            display_data = recent_data[['received_at', 'device_id', 'temperature', 'humidity', 'message_id']].tail(20)
            display_data = display_data.sort_values('received_at', ascending=False)
            st.dataframe(display_data, use_container_width=True)
    else:
        st.info("📡 Waiting for sensor data... Make sure your MQTT publisher is running.")
    
    # Auto-refresh every 2 seconds
    time.sleep(2)
    st.rerun()

if __name__ == "__main__":
    main()

"""
Installation and Usage Instructions:

1. Install required packages:
   pip install streamlit plotly pandas paho-mqtt

2. Update MQTT configuration:
   - Replace MQTT_BROKER, MQTT_USERNAME, and MQTT_PASSWORD with your actual values

3. Run the Streamlit app:
   streamlit run mqtt_subscriber_visualization.py

4. The web application will:
   - Display connection controls in the sidebar
   - Show real-time metrics for temperature and humidity
   - Plot live data using interactive charts
   - Provide a data table with recent messages
   - Auto-refresh every 2 seconds

5. Use this with either the Arduino publisher or Python simulation to see live data.

Features:
- Real-time MQTT data subscription
- Interactive Plotly charts with dual y-axes
- Statistics and current value displays
- Data management (clear, view recent)
- Connection status monitoring
- Auto-refresh functionality

Note: The app stores up to 1000 data points to manage memory usage effectively.
"""