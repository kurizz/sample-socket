import socket


def send_msg(sock, msg):
    total_sent_len = 0
    total_msg_len = len(msg)

    count = 0
    while total_sent_len < total_msg_len:
        count += 1
        print(f"send count: {count}")
        sent_len = sock.send(msg[total_sent_len:])
        if sent_len == 0:
            raise RuntimeError('socket connection broken')

        total_sent_len += sent_len

def recv_msg(sock, chunk_len=32):
    count = 0
    while True:
        count += 1
        print(f"receive count: {count}")
        received_chunk = sock.recv(chunk_len)
        if len(received_chunk) == 0:
            break

        yield received_chunk


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 80))

    request_text = 'GET / HTTP/1.0\r\n\r\n'
    request_bytes = request_text.encode('ASCII')
    send_msg(client_socket, request_bytes)

    for chunk in recv_msg(client_socket):
        rcv_text = chunk.decode("ASCII")
        print(rcv_text)

    client_socket.close()


if __name__ == '__main__':
    main()
