# chat_client.py
import socket

s = socket.socket()
s.connect(('127.0.0.1', 9000))   # replace CONTROLLER_IP with your server IP

while True:
    txt = input("You: ")
    s.send(txt.encode())
    data = s.recv(1024)
    if not data: break
    print("Server:", data.decode())

s.close()
