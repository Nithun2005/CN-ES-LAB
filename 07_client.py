# 07_client.py
from xmlrpc.client import ServerProxy, Fault, ProtocolError

host = "localhost"
port = 8000
url = f"http://{host}:{port}/"   # note trailing slash

s = ServerProxy(url, allow_none=True)

print("Simple Calculator using XML-RPC")
print("1.Add  2.Sub  3.Mul  4.Div")
choice = input("Enter your choice: ").strip()
try:
    a = float(input("Enter first number: ").strip())
    b = float(input("Enter second number: ").strip())
except ValueError:
    print("Invalid number")
    raise SystemExit(1)

try:
    if choice == "1":
        print("Result:", s.add(a, b))
    elif choice == "2":
        print("Result:", s.sub(a, b))
    elif choice == "3":
        print("Result:", s.mul(a, b))
    elif choice == "4":
        print("Result:", s.div(a, b))
    else:
        print("Invalid choice")
except ConnectionRefusedError:
    print("Connection refused: is the server running and address/port correct?")
except ProtocolError as e:
    print("Protocol error:", e)
except Fault as f:
    print("XML-RPC fault:", f)
except Exception as e:
    print("Unexpected error:", e)
