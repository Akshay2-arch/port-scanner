# port scanner
Multi-threaded TCP Port Scanner

Overview

A Python-based Multi-threaded TCP Port Scanner that identifies open TCP ports on a target host.

The project uses Python's built-in socket programming module to establish TCP connections with specified ports and determine whether they are open.

Multithreading is implemented using Python's threading module to scan multiple ports concurrently, reducing the time required compared to sequential scanning.

This project was developed to understand TCP/IP networking, socket programming, port scanning, and concurrent execution.


Features

TCP Port Scanning: Identifies open TCP ports on a target host.

Multithreading: Uses Python threads to scan multiple ports concurrently.

Custom Port Range: Allows users to specify starting and ending port numbers.

Hostname Resolution: Resolves domain names into IPv4 addresses.

Connection Timeout: Uses a 0.5-second timeout for connection attempts.

Open Port Detection: Uses connect_ex() to identify open ports.

Execution Time: Displays the total scanning time.


Technologies Used

Python 3

Socket Programming

Threading

TCP/IP Networking

Windows
