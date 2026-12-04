import csv
with open("samples.txt","r") as file:
   a=csv.reader(file)
   for row in a:
     print(row[1])
