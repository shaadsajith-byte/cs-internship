import csv

with open("devices.csv", "r") as file:

    reader = csv.reader(file)

    for i  in reader:
        print(i)
