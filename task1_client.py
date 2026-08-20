import socket

# Create a socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server IP address and port number
host = "127.0.0.1"
port = 5000

# Connect to the server
client_socket.connect((host, port))

print("Connected to server.")

# Message to send
message = "Hello Server! This is a message from the client."

# Send message to server
client_socket.send(message.encode())

print("Message sent:", message)

# Receive response from server
response = client_socket.recv(1024).decode()

print("Server response:", response)

# Close connection
client_socket.close()

print("Client connection closed.")