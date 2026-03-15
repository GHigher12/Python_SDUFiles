rtk_msg = "GNGGA,082156.00,3638.94014598,N,11701.25719006,E,1,28,0.7,92.5929,M,-7.5887,M,,*59"

rtk_list = rtk_msg.split(',')
utc = rtk_list[1]
latitude = float(rtk_list[2])/100  # 纬度
longitude = float(rtk_list[4])/100  # 经度
altitude = float(rtk_list[9])  # 高度
print(rtk_list)
print("纬度:", latitude, "经度:", longitude, "高度:", altitude)