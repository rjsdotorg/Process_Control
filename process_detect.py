import platform
import subprocess
import datetime

def show_windows_processes():
    try:
        output = subprocess.check_output("tasklist", shell=True).decode("utf-8", errors="ignore")
        lines = output.strip().split('\n')
        print("Running processes (Windows):\n")
        for line in lines[3:]:  # skip headers
            parts = line.split()
            if len(parts) >= 2:
                name = parts[0]
                pid = parts[1]
                print(f"-> {name} (PID: {pid})")
    except Exception as e:
        print(f"Error getting process list: {e}")

def show_unix_processes():
    try:
        output = subprocess.check_output("ps -eo pid,comm", shell=True).decode("utf-8", errors="ignore")
        lines = output.strip().split('\n')
        print("Running processes (Linux/macOS):\n")
        for line in lines[1:]:
            parts = line.strip().split(None, 1)
            if len(parts) == 2:
                pid, name = parts
                print(f"-> {name} (PID: {pid})")
    except Exception as e:
        print(f"Error getting process list: {e}")

def main():
    os_name = platform.system().lower()
    if "windows" in os_name:
        show_windows_processes()
    elif "linux" in os_name or "darwin" in os_name:
        show_unix_processes()
    else:
        print("Unsupported operating system.")

if __name__== "__main__":
    main()