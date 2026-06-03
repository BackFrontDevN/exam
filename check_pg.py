import socket
import struct

s = socket.socket()
s.settimeout(5)
s.connect(('127.0.0.1', 5432))
items = b'user\x00postgres\x00database\x00transactions_db\x00\x00'
packet = struct.pack('!I', 8 + len(items)) + struct.pack('!I', 196608) + items
s.sendall(packet)
data = s.recv(4096)
print('response:', data)
print('repr:', repr(data))
print('decoded:', data.decode('utf-8', errors='replace'))
s.close()
