import csv 

with open('shifts.txt') as shifts:
    print(shifts.read())
with open('summary.txt', 'w') as summary: 
    summary.write('Total shifts: 3')

with open('shifts.csv') as myShifts: 
    reader = csv.reader(myShifts)
    for row in reader:
        print(row)