SecureWatch: Network Security Monitoring and Threat Detection System

## Overview

SecureWatch is a Network Security Monitoring (NSM) system developed to capture, analyze, and visualize network traffic. The project uses Wireshark for packet capture, Python for traffic analysis and threat detection, and Streamlit for dashboard visualization.

The system identifies suspicious network behavior by analyzing captured packets and generating alerts based on predefined detection rules.

---

## Objectives

* Capture network traffic using Wireshark
* Analyze packet captures using Python
* Identify suspicious network activity
* Generate security alerts automatically
* Visualize findings through an interactive dashboard

---

## Tools and Technologies

* Python 3.14
* Wireshark
* PyShark
* Pandas
* Streamlit

---

## Project Structure

SecureWatch/

├── analyzer.py

├── dashboard.py

├── traffic.pcapng

├── alerts.csv

├── analysis_results.csv

└── README.md

---

## Features

### Packet Capture

Network traffic is captured using Wireshark and saved as a .pcapng file.

### Protocol Analysis

The analyzer extracts protocol information and counts occurrences of:

* QUIC
* TCP
* TLS
* DNS
* ARP
* ICMP
* SSDP
* IGMP

### Threat Detection

The system implements rule-based detection for:

* High DNS Activity
* High TCP Traffic
* Excessive ICMP Activity (Ping Sweep Detection)

### Alert Generation

Detected threats are exported to alerts.csv for reporting and dashboard visualization.

### Dashboard Visualization

Streamlit provides:

* Alert Summary
* Protocol Statistics
* Protocol Distribution Charts

---

## Workflow

1. Capture network traffic using Wireshark.
2. Save capture as traffic.pcapng.
3. Run analyzer.py to process packets.
4. Generate analysis_results.csv and alerts.csv.
5. Launch dashboard.py using Streamlit.
6. View alerts and network statistics through the dashboard.

---

## Sample Results

### Packets Analyzed

11,316 packets

### Top Protocols Detected

* QUIC: 9,494
* TCP: 513
* TLS: 458
* DNS: 312

### Alerts Generated

* High DNS Activity Detected
* High TCP Traffic Observed

---

## How to Run

### Install Dependencies

pip install pyshark pandas streamlit

### Run Traffic Analysis

python analyzer.py

### Launch Dashboard

python -m streamlit run dashboard.py

---

## Conclusion

SecureWatch demonstrates the core concepts of Network Security Monitoring by combining packet capture, traffic analysis, threat detection, alert generation, and dashboard visualization into a single system. The project provides practical insight into monitoring network activity and identifying suspicious behavior in real-world environments.

---

Author: Anika Shetty
