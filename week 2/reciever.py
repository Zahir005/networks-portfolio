import socket

host = 'localhost'  # IP address (localhost if running locally)
port = 65432        # Port number to bind

# Set up the server to listen for incoming connections
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    server_socket.bind((host, port))  # Bind the server to the host and port
    server_socket.listen(1)  # Listen for incoming connections
    print("Waiting for connection...")

    # Accept incoming connection from the sender
    conn, addr = server_socket.accept()
    print(f"Connection from {addr} has been established!")

    # Receive data from the sender
    data = conn.recv(1024)
    print(f"Received data: {data.decode()}")

    # Send a response back (optional)
    response = "Data received successfully"
    conn.sendall(response.encode())

    # Close the connection after communication
    conn.close()
except Exception as e:
    print(f"Error: {e}")
finally:
    server_socket.close()
