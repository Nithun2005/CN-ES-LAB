# server.py
from xmlrpc.server import SimpleXMLRPCServer

# define functions
def add(x, y): return x + y
def sub(x, y): return x - y
def mul(x, y): return x * y
def div(x, y): 
    if y != 0:
        return x / y
    else:
        return "Division by zero not allowed"

# create server object (host, port)
server = SimpleXMLRPCServer(("localhost", 8000))
print("XML-RPC Server running on port 8000...")

# register functions
server.register_function(add, "add")
server.register_function(sub, "sub")
server.register_function(mul, "mul")
server.register_function(div, "div")

# run server forever
server.serve_forever()
