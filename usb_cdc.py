import can
bus = can.Bus(interface='socketcan', channel='can1', bitrate=00000)
print(bus)