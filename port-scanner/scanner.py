import socket

HOST = "127.0.0.1"
PORT = 8000

client = socket.socket(socket.AF_INET,socket.SOCK_STREAM) #created a TCP socket object using IPV4 address
client.settimeout(2.0) #waits for 2 sec before timing out the conection attempt
result = client.connect_ex((HOST,PORT)) #Give result code acc connection attempt
client.close()

if result == 0:
    print(f"Port {PORT} is open on {HOST}")
else:
    print(f"Port {PORT} is closed on {HOST},result code: {result}")    



