from scapy.all import *

def analyze_packet(packet):
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst
        proto = packet[IP].proto
        
        print("\n📌 Packet Captured:")
        print("Source IP      :", src)
        print("Destination IP :", dst)
        print("Protocol       :", proto)

        if packet.haslayer(Raw):  # Has payload/data
            print("Payload:")
            try:
                print(packet[Raw].load)
            except:
                print("Could not decode payload.")

sniff(prn=analyze_packet, store=False)
