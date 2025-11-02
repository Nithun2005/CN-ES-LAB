import socket
import time

host = input("Enter host (like google.com): ")
port = 80  # HTTP port

try:
    s = socket.socket()
    start = time.time()
    s.connect((host, port))
    end = time.time()
    print(f"Ping successful to {host}")
    print(f"Response time: {(end - start)*1000:.2f} ms")
except:
    print(f"Ping failed! Cannot reach {host}")
finally:
    s.close()
