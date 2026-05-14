
#!/usr/bin/env python3

import socket
import sys
import time
import threading

usage = "python3 port_scanner.py TARGET START_PORT END_PORT"

print("-" * 50)
print("Port Scanner")
print("-" * 50)

start_time = time.time()

if len(sys.argv) != 4:
    print(usage)
    sys.exit(1)

try:
    target = socket.gethostbyname(sys.argv[1])

except socket.gaierror:
    print("Name Resolution Error")
    sys.exit()

start_port = int(sys.argv[2])
end_port = int(sys.argv[3])

print(f"Scanning target: {target}")

threads = []


def scan_port(port):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")

    s.close()


for port in range(start_port, end_port + 1):

    thread = threading.Thread(
        target=scan_port,
        args=(port,)
    )

    threads.append(thread)

    thread.start()


# Wait for all threads to finish
for thread in threads:
    thread.join()

end_time = time.time()

print("-" * 50)
print(f"Scanning completed in {end_time - start_time:.2f} seconds")
