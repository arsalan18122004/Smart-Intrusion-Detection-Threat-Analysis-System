# Smart Intrusion Detection & Threat Analysis System

## Overview

The Smart Intrusion Detection & Threat Analysis System is a Python-based desktop application developed using Tkinter. The system provides a simple graphical user interface (GUI) for user authentication and intrusion detection. It analyzes system logs and identifies potential security threats using predefined attack keywords.

This project demonstrates basic cybersecurity concepts including Authentication, Authorization, and Accounting (AAA Framework), along with intrusion detection and threat analysis.

## Features

* User Authentication using AAA Framework
* Graphical User Interface (GUI) built with Tkinter
* Secure Login System
* Log Analysis and Monitoring
* Detection of Suspicious Activities
* Threat Alerts and Notifications
* Interactive Status Indicators with Emojis
* Scrollable Log Viewer

## Technologies Used

* Python 3
* Tkinter
* ScrolledText Widget
* MessageBox Module

## Attack Detection Keywords

The system detects intrusions based on the following keywords:

* failed login
* port scan
* unauthorized
* malware
* attack

If any of these keywords are found in the logs, the system generates an intrusion alert.

## Project Structure

SmartIDS/
│
├── main.py
├── README.md
│
└── Assets (Optional)

## How It Works

1. Launch the application.
2. Login using valid credentials.
3. Enter system logs in the log analysis area.
4. Click the "Analyze Logs" button.
5. The system scans the logs for suspicious keywords.
6. If a threat is detected, an alert is displayed.
7. Otherwise, the system reports that it is secure.

## Default Login Credentials

Username: admin

Password: admin123

## Installation

1. Install Python 3.
2. Download or clone the project.
3. Open a terminal in the project folder.
4. Run the application using:

python main.py

## Future Enhancements

* AI-Based Threat Detection
* Real-Time Network Monitoring
* Database Integration
* User Management System
* Advanced Malware Analysis
* Log File Import Feature
* Threat Severity Classification

## Learning Outcomes

This project helps in understanding:

* Cybersecurity Fundamentals
* AAA Framework
* Intrusion Detection Systems (IDS)
* Threat Analysis Techniques
* Python GUI Development
* Event-Driven Programming

## Author

Arsalan Mohsin

## License

This project is developed for educational and academic purposes.
