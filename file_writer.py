import os.path
import csv

filewriter = open("example2.txt", "w")
filewriter.write("This is an example of writing to a file.\n")
filewriter.write("We can write multiple lines.\n")
filewriter.write("File writing is important for data storage.\n")
filewriter.close()

print("File 'example2.txt' has been written successfully.")

filereader = open("example2.txt", "r")
content = filereader.read()
filereader.close()
print("Content of 'example2.txt':")
print(content)

with open("output_data.csv", "w", newline='') as filewriter_csv:
    csv_writer = csv.writer(filewriter_csv, delimiter=',' )
    csv_writer.writerow(["Name", "Age", "City"])
    csv_writer.writerow(["Alice", 30, "New York"])
    csv_writer.writerow(["Selom", 25, "Los Angeles"])

print("CSV file 'output_data.csv' has been written successfully.")
filewriter_csv.close()

with open("output_data.csv", "r") as filereader_csv:
    csv_reader = csv.reader(filereader_csv, delimiter=',')
    for row in csv_reader:
        print(row)

print("Content of 'output_data.csv':")
filewriter_csv.close()