import socket
import base64
import serial

COM = 'COM15'                   # RTK模块的串口号
BPS = 115200                    # RTK模块的串口波特率



RTK = serial.Serial(COM, BPS, timeout=0.01)
print("等待RTK模块定位...")
while True:
    data = RTK.readline()
    if len(data):
        strNMEA = data.decode("ascii")
        seg = strNMEA.split(',')
        if seg[0] == "$GNGGA":
            if len(seg[6]) and seg[6]!='0':
                strGNGGA = strNMEA + "\r\n\r\n"
                print(strGNGGA)
                break