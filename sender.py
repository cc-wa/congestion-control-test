import socket
import time
import sys

def main():
    # 命令行参数
    ip = sys.argv[sys.argv.index('--ip') + 1]
    port = int(sys.argv[sys.argv.index('--port') + 1])
    duration = int(sys.argv[sys.argv.index('--duration') + 1])

    # 创建 UDP  socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_addr = (ip, port)

    # === 你的拥塞控制参数 ===
    bitrate = 500  # 初始速率：500 kbps
    min_bitrate = 100
    max_bitrate = 5000
    ack_count = 0
    loss_count = 0
    start_time = time.time()

    print(f"[MyCC] 启动，目标运行 {duration} 秒")

    try:
        while time.time() - start_time < duration:
            # 发送数据包（模拟）
            sock.sendto(b'X' * 1000, server_addr)

            # 非阻塞等待 ACK
            sock.settimeout(0.01)
            try:
                data, _ = sock.recvfrom(100)
                # 收到 ACK → 加性增
                ack_count += 1
                bitrate = min(bitrate + 50, max_bitrate)
            except socket.timeout:
                # 丢包/超时 → 乘性减
                loss_count += 1
                bitrate = max(bitrate * 0.5, min_bitrate)

            # 控制发送速率
            time.sleep(1000 * 8 / (bitrate * 1000))

    finally:
        print(f"[MyCC] 结束 | 速率：{bitrate:.0f} kbps | ACK：{ack_count} | 丢包：{loss_count}")
        sock.close()

if __name__ == '__main__':
    main()