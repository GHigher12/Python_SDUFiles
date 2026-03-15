# -*- coding:utf-8 -*-
import socket
import base64
import serial

COM = 'COM15'                   # RTK妯″潡鐨勪覆鍙ｅ彿
BPS = 115200                    # RTK妯″潡鐨勪覆鍙ｆ尝鐗圭�?
NtripIP = '114.132.168.105'     # Ntrip鐨処P鍦板�?
NtripPort = 8002                # Ntrip鐨勭鍙ｅ彿
NtripPoint = 'wit365'             # Ntrip鐨勬寕杞界偣
NtripUser =  'v2ayri8y'          # Ntrip鐨勭敤鎴峰悕
NtripPwd  = '123456'              # Ntrip鐨勫瘑鐮�?


RTK = serial.Serial(COM, BPS, timeout=0.01)


ntrip = socket.socket()
ntrip.connect((NtripIP,NtripPort))

user_pwd = base64.b64encode(bytes(NtripUser+':'+NtripPwd, 'utf-8')).decode("utf-8")
httpHead = "GET /"+NtripPoint+" HTTP/1.0\r\nUser-Agent: NTRIP GNSSInternetRadio/1.4.10\r\nAccept: */*\r\nConnection: close\r\nAuthorization: Basic "+user_pwd+"\r\n\r\n"
ntrip.send(httpHead.encode())
data = ntrip.recv(1024)
print(data)
ntrip.send(strGNGGA.encode())

while True:
    data = RTK.read(102400)
    if len(data):
        print(data.decode("ascii"))
    data = ntrip.recv(102400)
    RTK.write(data)
exit()
