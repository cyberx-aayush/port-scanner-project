# 🔍 Multi-Threaded Port Scanner

A Python-based Multi-Threaded Port Scanner that scans a target IP address within a user-defined port range and identifies open ports. This project utilizes Python's `socket` and `threading` modules to perform fast and efficient network scanning.

---

## 📖 Overview

Port scanning is a fundamental technique used in network administration and cybersecurity to discover open ports and services running on a target system.

This tool allows users to:

- Specify a target IP address
- Define a custom port range
- Scan ports concurrently using multithreading
- Display all open ports found during the scan

---

## ✨ Features

✅ Custom target IP scanning

✅ User-defined port range

✅ Multi-threaded scanning for faster performance

✅ Displays open ports in real-time

✅ Lightweight and easy to use

✅ Built entirely in Python

---

## 🛠 Technologies Used

- Python 3
- Socket Programming
- Multithreading (`threading` module)

---

## 📂 Project Structure

```text
Port-Scanner/
│
├── port_scanner.py
├── README.md
└── screenshots/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/port-scanner.git
```

### 2. Navigate to Project Directory

```bash
cd port-scanner
```

### 3. Run the Program

```bash
python port_scanner.py
```

---

## 🚀 Usage

When the program starts, enter:

```text
Enter target IP: 127.0.0.1
Start Port: 1
End Port: 1000
```

Example Output:

```text
Scanning Target: 127.0.0.1
Scanning from 1 to 1000
--------------------------------------------------

[OPEN] Port 80
[OPEN] Port 443

Scan Completed!
Open Ports: [80, 443]
```

---

## 🔧 How It Works

1. User enters the target IP address.
2. User specifies a starting and ending port.
3. A separate thread is created for each port.
4. The scanner attempts a TCP connection using `socket.connect_ex()`.
5. If the connection succeeds, the port is marked as open.
6. After all threads finish, the list of open ports is displayed.

---

## 🎯 Learning Objectives

This project helped in understanding:

- Networking Fundamentals
- TCP/IP Protocol
- Socket Programming
- Multithreading in Python
- Cybersecurity Basics
- Port Scanning Techniques

---

## ⚠️ Disclaimer

This tool is intended strictly for educational and authorized security testing purposes.

Do not scan systems, networks, or devices without explicit permission. Unauthorized scanning may violate laws, regulations, or organizational policies.

---

## 👨‍💻 Author

**Aayush Kumar Ranjan**

Cybersecurity Enthusiast | Python Developer | Ethical Hacking Learner

---

## ⭐ Support

If you found this project useful, please consider giving it a Star ⭐ on GitHub.
