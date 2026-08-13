from datetime import datetime
from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw


def packet_callback(packet):
    print("\n" + "=" * 60)
    print(f"Time           : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Packet Size    : {len(packet)} bytes")

    if IP in packet:
        print(f"Source IP      : {packet[IP].src}")
        print(f"Destination IP : {packet[IP].dst}")

        if TCP in packet:
            print("Protocol       : TCP")
            print(f"Source Port    : {packet[TCP].sport}")
            print(f"Destination Port: {packet[TCP].dport}")

        elif UDP in packet:
            print("Protocol       : UDP")
            print(f"Source Port    : {packet[UDP].sport}")
            print(f"Destination Port: {packet[UDP].dport}")

        elif ICMP in packet:
            print("Protocol       : ICMP")

        else:
            print("Protocol       : Other")

        if Raw in packet:
            payload = bytes(packet[Raw].load)
            preview = payload[:50]
            print(f"Payload        : {preview!r}")

        else:
            print("Payload        : None")

    else:
        print("Non-IP Packet")

    print("=" * 60)


print("[*] Starting Network Sniffer...")
print("[*] Interface: eth0")
print("[*] Capturing 20 packets...\n")

sniff(
    iface="eth0",
    prn=packet_callback,
    count=20
)

print("\n[*] Capture completed.")
