import psutil
import platform
import time

def monitor_system():

    print("\n===================================")
    print("       OS RESOURCE MONITOR")
    print("===================================")

    # Operating System
    print("\nOperating System:", platform.system())

    # CPU Monitoring
    cpu_usage = psutil.cpu_percent(interval=1)
    print("CPU Usage:", cpu_usage, "%")

    # RAM Monitoring
    memory = psutil.virtual_memory()
    print("RAM Usage:", memory.percent, "%")
    print("Total RAM:", round(memory.total / (1024 ** 3), 2), "GB")

    # Disk Monitoring
    disk = psutil.disk_usage('/')
    print("Disk Usage:", disk.percent, "%")

    # Process Monitoring
    print("\nTop 5 Processes by CPU Usage:")
    print("-----------------------------------")
    print("{:<10} {:<20} {:<10}".format("PID", "NAME", "CPU %"))

    processes = []

    for process in psutil.process_iter(['pid', 'name']):
        try:
            process.cpu_percent()
            processes.append(process)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    time.sleep(1)

    process_data = []

    for process in processes:
        try:
            cpu = process.cpu_percent()
            process_data.append((process.pid, process.name(), cpu))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    process_data.sort(key=lambda x: x[2], reverse=True)

    for pid, name, cpu in process_data[:5]:
        print("{:<10} {:<20} {:<10.1f}".format(pid, name[:20], cpu))

    print("\n===================================")


if __name__ == "__main__":
    monitor_system()
