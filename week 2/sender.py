import socket

host = 'localhost'  # IP address (localhost if running locally)
port = 65432        # Port number to connect to the receiver

# Set up the sender client to connect to the receiver
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    print("Attempting to connect to the receiver...")
    client_socket.connect((host, port))  # Connect to the receiver server
    print("Connected to the server!")

    # Send data to the receiver
    message = "Hello, receiver! This is a message from the sender."
    client_socket.sendall(message.encode())

    # Wait for response from the receiver
    response = client_socket.recv(1024)
    print(f"Received from server: {response.decode()}")

except Exception as e:
    print(f"Error: {e}")
finally:
    client_socket.close()
