import re

def extract_numbers(text):
    numbers = re.findall(r'0x\w\w', text[:])
    return numbers

def convert_to_hex(numbers):
    hex_values = []
    for number in numbers:
        hex_value = int(number, 16)
        hex_values.append(hex_value)
    return hex_values

text = input("指令：")
numbers = extract_numbers(text)
# 0x03 0x01 0x01 0x00 0x67 0x01 0x00 0x00 0xC7 0x01 0x01 0x00 0xBA
print(numbers)
hex_values = convert_to_hex(numbers)
print(hex_values)
int_sum = sum(hex_values)
hex_sum = hex(int_sum)
print("总和为  {}".format(hex_sum))
print("后两位为  {}".format(hex_sum[-2:]))