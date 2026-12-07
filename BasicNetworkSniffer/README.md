# Basic Network Sniffer

Basic Network Sniffer is a Python program that listens to network traffic and displays information about packets passing through a network interface. This project uses Scapy, a Python library for capturing and inspecting packets.

## What it displays

- Source and destination IP addresses
- TCP, UDP, or ICMP protocol information
- TCP or UDP port numbers
- DNS query names when Scapy can decode them
- Up to the first 32 bytes of a packet payload
- A count of captured packets by protocol

Notes
HTTPS payload data is encrypted, so the program can show packet details but generally cannot reveal the contents of encrypted messages.