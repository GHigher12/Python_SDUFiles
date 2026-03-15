filePath = "Gnss_datas.txt"
file = open(filePath, 'r')
Gnss_List = []
# heading = 0
# heading_valid = 0
for line in file:
    Gnss_data = line.strip()
    if Gnss_data:
        Gnss_split = Gnss_data.split(',')
        i = 0
        if Gnss_split[0] == '$GNGGA':
            strGNG = Gnss_split
            latitude = float(strGNG[2])/100  # 纬度
            longitude = float(strGNG[4])/100  # 经度
            altitude = float(strGNG[9])  # 高度
            print("纬度:", latitude, "经度:", longitude, "高度:", altitude)
            # print(strGNG)
        elif Gnss_split[0] == '#UNIHEADINGA':
            strUNI = Gnss_split
            strheading = strUNI[9].split(";")[1]
            if strheading == "SOL_COMPUTED":
                heading = 1
            else:
                heading = 0
            heading_valid = float(strUNI[12])
            print("方向角标志位:", heading, "方向角:" ,heading_valid)
            # print(strUNI)
            Gnss_List.append([latitude, longitude, altitude, heading, heading_valid])
print(Gnss_List)