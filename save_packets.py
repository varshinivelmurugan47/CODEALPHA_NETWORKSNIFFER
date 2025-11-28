from scapy.all import *

print("Sniffing 50 packets... Please wait.")

# Capture 50 packets
packets = sniff(count=50)

# Save the packets to capture.pcap file
wrpcap("capture.pcap", packets)

print("Saved to capture.pcap")
