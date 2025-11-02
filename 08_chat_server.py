# chat_server.py
import socket

s = socket.socket()
s.bind(('127.0.0.1', 9000))
s.listen(1)
print("Listening on port 9000...")
conn, addr = s.accept()
print("Connected:", addr)

while True:
    msg = conn.recv(1024)
    
    if msg.decode() == "quit": break
    print("Client:", msg.decode())
    reply = input("You: ")
    conn.send(reply.encode())

conn.close()
s.close()
