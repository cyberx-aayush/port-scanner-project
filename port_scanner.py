import socket
import threading

target = input("Enter target IP: ")

# 👇 NEW (Step 6)
start = int(input("Start Port: "))
end = int(input("End Port: "))

print(f"\nScanning Target: {target}")
print(f"Scanning from {start} to {end}")
print("-" * 50)

open_ports = []

def scan(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        if s.connect_ex((target, port)) == 0:
            print(f"[OPEN] Port {port}")
            open_ports.append(port)

        s.close()
    except:
        pass

threads = []

# 👇 UPDATED LOOP
for port in range(start, end + 1):
    t = threading.Thread(target=scan, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nScan Completed!")
print("Open Ports:", open_ports)