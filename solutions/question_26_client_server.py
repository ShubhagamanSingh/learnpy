"""Question 26: Simple student-result client/server using sockets.

Communication process:
1. The server creates a TCP socket, binds to a host/port, and listens.
2. The client connects to that address and sends a roll number.
3. The server accepts the connection, receives the request, looks up the
   result, and sends a reply.
4. Both sides close the connection automatically through context managers.

Run the server first:
    python question_26_client_server.py server
Then run the client in another terminal:
    python question_26_client_server.py client --roll S001
"""

import argparse
import socket


RESULTS = {"S001": "Pass - 82%", "S002": "Pass - 74%", "S003": "Fail - 36%"}


def run_server(host: str, port: int) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()
        print(f"Server listening on {host}:{port}. Press Ctrl+C to stop.")
        while True:
            connection, address = server.accept()
            with connection:
                roll_number = connection.recv(1024).decode("utf-8").strip().upper()
                response = RESULTS.get(roll_number, "Result not found")
                connection.sendall(response.encode("utf-8"))
                print(f"Served {roll_number!r} to {address}")


def run_client(host: str, port: int, roll_number: str) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(10)
        client.connect((host, port))
        client.sendall(roll_number.encode("utf-8"))
        response = client.recv(1024).decode("utf-8")
    print(f"Server response: {response}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("server", "client"))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--roll", default="S001")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if args.mode == "server":
        run_server(args.host, args.port)
    else:
        run_client(args.host, args.port, args.roll)
