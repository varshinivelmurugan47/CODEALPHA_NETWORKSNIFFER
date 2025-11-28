from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

print("Starting basic packet sniffer...")
sniff(prn=packet_callback, store=False)
