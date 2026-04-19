class ProtocolError(Exception):
    pass

def parse_status(line: str):
    parts = line.split()
    if len(parts) < 2:
        raise ProtocolError("Invalid response format")

    code = int(parts[0])
    message = parts[1]

    return code, message, parts[2:]
