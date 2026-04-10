import socket
import sys
import time

def main():
    port = int(sys.argv[sys.argv.index('--port') + 1])
    duration = int(sys.argv[sys.argv.index('--duration') + 1])

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('0.0.0.0', port))
    start_time = time.time()

    print(f"[MyCC Receiver] 启动，端口 {port}")

    try:
        while time.time() - start_time < duration:
            try:
                data, addr = sock.recvfrom(4096)
                # 收到包立刻回 ACK
                sock.sendto(b'ACK', addr)
            except socket.timeout:
                continue
    finally:
        print(f"[MyCC Receiver] 结束")
        sock.close()

if __name__ == '__main__':
    main()