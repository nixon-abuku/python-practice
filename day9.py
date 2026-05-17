shifts = ["Sunday", "Monday", "Tuesday", "Wednesday"]
print(shifts[0])
print(len(shifts))

for shift in shifts: 
    print(shift)

updatedShifts = [
    {"day": "Sunday", "hours":10},
    {"day": "Monday", "hours": 12}, 
]
print(updatedShifts[0]["hours"])

def printShift(updatedShifts): 
    print(f"{updatedShifts['day']}: {updatedShifts['hours']}")

printShift(updatedShifts[0])
printShift(updatedShifts[1])

