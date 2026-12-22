#!/usr/bin/env python3
"""Ask the running container for a blocked name and expect the sinkhole's answer.

    docker compose up --build --detach --wait
    python samples/docker_check.py

Standard library only, so it runs on a machine without the project's dependencies.
The name is on the bundled blocklist, so no upstream resolver is involved.
"""

import socket
import struct
import sys

NAME = "doubleclick.net"
SERVER = ("127.0.0.1", 5300)


def main() -> None:
    labels = b"".join(bytes([len(part)]) + part.encode() for part in NAME.split("."))
    question = labels + b"\x00" + struct.pack("!HH", 1, 1)  # A, IN
    query = struct.pack("!HHHHHH", 0x5353, 0x0100, 1, 0, 0, 0) + question
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(5)
        sock.sendto(query, SERVER)
        reply, _ = sock.recvfrom(512)
    answer = socket.inet_ntoa(reply[-4:])
    if reply[:2] != query[:2] or answer != "0.0.0.0":
        sys.exit(f"{NAME} was not sinkholed: {reply!r}")
    print(f"{NAME} -> {answer} (blocked)")


if __name__ == "__main__":
    main()
