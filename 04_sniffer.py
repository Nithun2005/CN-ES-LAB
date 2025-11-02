import socket

# Create a raw socket
s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)

# Get the host IP
host_ip = socket.gethostbyname(socket.gethostname())

# Bind socket to the host
s.bind((host_ip, 0))

# Include IP headers
s.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

# Enable promiscuous mode (for Windows)
s.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

print("Packet Sniffer Started... Press Ctrl+C to stop.\n")

# Capture packets
while True:
    data, addr = s.recvfrom(65565)
    print(f"Packet received from: {addr}")
    print(f"Packet length: {len(data)} bytes")
    print(f"Raw Data: {data[:60]}")  # print first 60 bytes only
    print("-" * 60)
