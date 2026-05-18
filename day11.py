# PROJECT : SCRIPT THAT READS SHIFTS DATA FROM CSV FILE AND SUMMARIZES IT 
# INPUTS : csv file containg shifts 
# OUTPUTS : csv file containing summary of the shifts 

# STEP BY STEP 
# 1. import the csv
# 2. use with .csvopen and .csvreader to open and read the file 
# 3. Calculate the pay and hours of  the shifts and total 
# 3. Use with  .csvopen and .csv writer w to open a new file and wirte the summary of the shifts in it 

# EXPECTED OUTPUT 
## WEEK, Hours, rate, check   
## week 1 40, 25, $1000
## week 2, 80, 25,    $2000

import csv

with open('shifts2.csv') as shifts:
    reader = csv.reader(shifts) 
    next(reader)
    total_hours = 0 
    total_pay = 0
    for row in reader:
        hours = int(row[1])
        rate = int(row[2])
        pay = hours * rate 
        total_pay = total_pay + pay 
        total_hours = total_hours + hours
    print(f"Your total pay is ${total_pay} and you worked for {total_hours}hours")
with open('summaryshift2.csv', 'w') as mySummay:
    writer = csv.writer(mySummay)
    writer.writerow(['total_hours', 'total_pay'])
    writer.writerow([total_hours, total_pay])