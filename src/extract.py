import csv

students = []

with open("data/input/student.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append(row)