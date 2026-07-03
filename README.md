# HoneyPot-Using-Kali-Linux
A Python-based SSH honeypot that captures login attempts, detects brute-force attacks, and logs attacker activity for cybersecurity research and learning.

# 🍯 SSH Honeypot & Brute Force Detection Lab

A Python-based SSH honeypot built to simulate an SSH service, capture authentication attempts, and analyze brute-force attacks in a controlled environment.

> ⚠️ This project is intended **only for educational purposes and authorized security testing**.

---

## Features

- Fake SSH login service
- Captures:
  - Source IP address
  - Username
  - Password
  - Timestamp
- Logs all authentication attempts
- Detects repeated login attempts from the same IP
- Simulates a realistic SSH banner
- Custom Python attacker script for brute-force simulation
- Compatible with Kali Linux testing environment

---

## Technologies Used

- Python 3
- Socket Programming
- File Logging
- Kali Linux
- VirtualBox
- Networking Fundamentals

---

## Project Structure

```
honeypot/
│
├── app.py              # Honeypot server
├── attacker.py         # Brute-force simulator
├── logs.txt            # Captured login attempts
└── README.md
```

---

## How it Works

1. Start the honeypot server.
2. The server listens for incoming TCP connections.
3. A fake SSH banner is presented to the client.
4. The client is prompted for:
   - Username
   - Password
5. Credentials are recorded with timestamp and source IP.
6. The honeypot denies access and closes the connection.
7. Repeated attempts from the same IP can be identified as potential brute-force attacks.

---

## Example Log

```
2026-03-24 16:10:39
IP: 10.95.200.133
Username: admin
Password: 123456
Attempts: 12
```

---

## Example Architecture

```
            +--------------------+
            |   Kali Linux VM    |
            |  (Attack Machine)  |
            +---------+----------+
                      |
                      |
             TCP Connection
                      |
                      ▼
            +--------------------+
            | Python Honeypot    |
            | Fake SSH Service   |
            +---------+----------+
                      |
             Capture Credentials
                      |
                      ▼
              logs.txt / Dashboard
```

---

## Future Improvements

- Flask-based monitoring dashboard
- SQLite database logging
- GeoIP lookup
- Attack analytics
- Email alerts
- IP reputation lookup
- Docker deployment
- Multiple honeypot services (FTP, HTTP, Telnet)
- Session recording
- Real SSH protocol emulation using Paramiko

---

## Learning Outcomes

This project helped explore:

- Socket Programming
- Client-Server Communication
- Honeypot Design
- SSH Authentication Flow
- Brute Force Attack Simulation
- Attack Logging
- Network Security
- Intrusion Detection Concepts

---

## Disclaimer

This project is developed solely for educational purposes, cybersecurity research, and testing within authorized environments.

Do not deploy this software on networks or systems without explicit permission.

The author assumes no responsibility for misuse.
