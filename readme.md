# OS Resource Monitor

A lightweight Python-based Operating System Resource Monitor that displays CPU utilization, RAM usage, disk utilization, and running processes.

## Project Overview

This project demonstrates basic Operating System concepts through a Python application.

It uses the `psutil` library to collect system resource information and displays the results in the terminal.

## Features

- CPU utilization monitoring
- RAM usage monitoring
- Total memory information
- Disk utilization monitoring
- Top 5 processes sorted by CPU usage
- Operating system identification

## Technologies Used

- Python 3
- psutil
- Ubuntu (WSL)
- Windows 11
- Visual Studio Code

## Project Structure

```text
os-resource-monitor/
├── monitor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/os-resource-monitor.git
cd os-resource-monitor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the project

```bash
python monitor.py
```

## Operating System Concepts Demonstrated

### 1. Process Management
Retrieves information about running processes, including PID, process name, and CPU utilization.

### 2. Memory Management
Displays RAM usage and total memory information.

### 3. CPU Management
Monitors CPU utilization as a percentage.

### 4. Disk Management
Displays the percentage of disk space currently being used.

## Platform Support

The project can run on:

- Ubuntu Linux
- Ubuntu through Windows Subsystem for Linux (WSL)
- Windows 11

Note: When running in WSL, the program monitors the Linux environment rather than the entire Windows host.

## Author

Tesha Akter

## License

This project is developed for educational purposes.
