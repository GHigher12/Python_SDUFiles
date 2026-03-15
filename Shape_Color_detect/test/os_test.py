import os

print(os.name)
print(os.environ)
print(os.sep)
print(os.pathsep)
# print(os.linesep)

# 文件和目录
# os.mkdir("new")
# os.rmdir("new")
print(os.getcwd())

floderPath = 'imgs'
myList = os.listdir(floderPath)
print(myList)

