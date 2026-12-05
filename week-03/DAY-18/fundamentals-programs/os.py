import os

if os.path.exists("example.txt"):
    print("File exists")

else:
    print("File does not exist")


files = os.listdir(".")

for file in files:
    print(file)
