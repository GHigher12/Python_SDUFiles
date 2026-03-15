import can
import time
# 创建 CAN 总线对象，根据实际串口转 CAN 设备及参数配置，这里以虚拟通道示例，实际需替换为正确的接口、波特率等
bus = can.interface.Bus(
    bustype='serial',  # 若串口转 CAN 设备在 python-can 中对应 bustype 为'serial'，实际按设备适配
    channel='COM5',  # 串口端口，根据实际修改，如 '/dev/ttyUSB0'（Linux）
    baudrate=1000000  # CAN 波特率，根据实际网络设置
)

# 构造红框中的 CAN 报文，ID 等参数从表格中获取
# 控制字 0x2F 对应的报文（ID=0x601 等，需确认报文格式，这里假设是标准帧、数据段按表格）
msg1 = can.Message(
    arbitration_id=0x601,
    data=[0x2B, 0x40, 0x60, 0x00, 0x2F, 0x00, 0x00, 0x00],  # 数据部分，按实际报文字节排列，需与表格完全一致
    is_extended_id=False
)

# 位置缓存 50000pu 对应的报文（ID=0x601 等，数据按需构造）
msg2 = can.Message(
    arbitration_id=0x601,
    data=[0x23, 0x7A, 0x60, 0x00, 0x50, 0xC3, 0x00, 0x00],
    is_extended_id=False
)

try:
    # 发送控制字报文
    bus.send(msg1)
    print("控制字报文发送成功")
    time.sleep(2)
    # 发送位置缓存报文
    bus.send(msg2)
    print("位置缓存报文发送成功")

    # 接收消息
    message = bus.recv(1.0)  # 超时时间1秒
    if message is not None:
        print(f"收到消息: {message}")
finally:
    bus.shutdown()
    print("CAN总线已关闭")
# except can.CanError as e:
#     print("发送报文失败:", e)