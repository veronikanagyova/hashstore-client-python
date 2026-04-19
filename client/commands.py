import os
from .connection import Connection
from .protocol import parse_status, ProtocolError


def list_files():
    with Connection() as conn:
        conn.send_line("LIST")

        line = conn.recv_line()
        code, msg, rest = parse_status(line)

        if code != 200:
            print(f"Error: {msg}")
            return

        count = int(rest[0])
        print(f"\nFiles on server ({count}):\n")

        for _ in range(count):
            print(conn.recv_line())


def get_file(file_hash: str):
    with Connection() as conn:
        conn.send_line(f"GET {file_hash}")

        line = conn.recv_line()
        code, msg, rest = parse_status(line)

        if code != 200:
            print(f"Error: {msg}")
            return

        length = int(rest[0])
        description = " ".join(rest[1:])

        data = conn.recv_exact(length)

        filename = f"down_{description}"
        with open(filename, "wb") as f:
            f.write(data)

        print(f"Downloaded: {filename}")


def upload_file(filepath: str, description: str):
    if not os.path.exists(filepath):
        print("File not found.")
        return

    with open(filepath, "rb") as f:
        data = f.read()

    with Connection() as conn:
        conn.send_line(f"UPLOAD {len(data)} {description}")
        conn.send_data(data)

        line = conn.recv_line()
        code, msg, rest = parse_status(line)

        if code == 200:
            print(f"Stored with hash: {rest[0]}")
        elif code == 409:
            print(f"Already exists: {rest[0]}")
        else:
            print(f"Error: {msg}")


def delete_file(file_hash: str):
    with Connection() as conn:
        conn.send_line(f"DELETE {file_hash}")

        line = conn.recv_line()
        code, msg, _ = parse_status(line)

        if code == 200:
            print("Deleted successfully.")
        else:
            print(f"Error: {msg}")
