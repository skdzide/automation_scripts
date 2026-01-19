import os.path
import csv
import json


filename = "example1.txt"

if os.path.isfile(filename):
    with open(filename, "r") as f:
        content = f.read()
        print(content)
        print("File read - First Instance ")
        print()
else:
    print(f"File '{filename}' does not exist.")

    
# Read file
testFile = open("example.txt","r")
data = testFile.read()
testFile.close()
print(data)
print("File read - Second Instance ")
print()

# Read file line by line using for loop
testFile = open("example.txt","r")
lines = testFile.readlines()
for line in lines:
    print(line)
print("File read - Third Instance ")
print()
testFile.close()

# Read file line by line with while loop
testFile = open("example.txt", "r")
line = testFile.readline()
while line:
    print(line)
    line = testFile.readline()
print("File read - Fourth Instance ")
print()
testFile.close()

new_list = ['abc', 'def', 'ghi', 'jkl']
for xline in new_list:
    print(xline)


with open("data.csv", "r") as csvfile:
    reader = csv.reader(csvfile, delimiter=',')

    for row in reader:
        print(row)

with open("data.json", "r") as jsonfile:
    data = json.load(jsonfile)

print(data)
print("File read - Fifth Instance ")
print()
