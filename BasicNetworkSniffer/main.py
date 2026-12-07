from scapy.sendrecv import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.packet import Raw
from scapy.layers.dns import DNS
from collections import Counter

packet_count = Counter()

def show_packet(packet):
    if IP not in packet:
        return

    ip = packet[IP]
    protocol = "Another IP protocol"
    transport = "Other"

    if TCP in packet:
        transport = f"TCP {packet[TCP].sport}, {packet[TCP].dport}"
    elif UDP in packet:
        transport = f"UDP {packet[UDP].sport}. {packet[UDP].dport}"
    elif ICMP in packet:
        transport = "ICMP"

    if DNS in packet and packet[DNS].qd:
        raw_name = packet[DNS].qd.qname
        if isinstance(raw_name, bytes):
            name = raw_name.decode("utf-8", errors="replace")
        else:
            name = str(raw_name)
        name = name.rstrip(".")
    else:
        protocol = transport

    packet_count[transport.split()[0]] += 1

    print(f"{ip.src}->{ip.dst} | {protocol}")

    if Raw in packet:
        payload = bytes(packet[Raw].load)
        print(f"Payload, first 32 bytes: {payload[:32]!r}")

print("Capture started.. waiting for 20 packets")
sniff(count=100, store=0, prn=show_packet, filter="ip")
print("\nProtocol summary:")
for protocol_name, total in packet_count.most_common():
    print(f"{protocol_name}: {total}")
print("Capture ended.")