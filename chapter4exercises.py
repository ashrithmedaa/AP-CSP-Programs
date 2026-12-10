

#Ashrith Meda, Chapter 4 Exercises

#1
bugsCollected = int(input("Enter the number of bugs collected on day 1: "))
totalBugs = bugsCollected

for day in range(2, 8):
    bugsCollected = int(input(f"Enter the number of bugs collected on day {day}: "))
    totalBugs += bugsCollected

print(f"Total number of bugs collected over 7 days: {totalBugs}")

#2
CaloriesBurnedPerMinute = 4.2

for minutes in range(10, 31, 5):
    totalCaloriesBurned = CaloriesBurnedPerMinute * minutes
    print(f"Calories burned in {minutes} minutes: {totalCaloriesBurned}")

#3
budgetedAmount = float(input("Enter the budgeted amount: "))
anotherExpense = 'y'
while anotherExpense.lower() == 'y':
    expense = float(input("Enter an expense: "))
    budgetedAmount -= expense
    print(f"Remaining budgeted amount: {budgetedAmount}")
    anotherExpense = input("Do you have another expense? (y/n): ")

else:
    print(f"Final remaining budgeted amount: {budgetedAmount}")
    print("You are over budget!" if budgetedAmount < 0 else "You are within budget.")


#4
speedOfVehicle = float(input("Enter the speed of the vehicle in miles per hour: "))
hoursTraveled = int(input("Enter the number of hours traveled: "))

for hour in range(1, hoursTraveled + 1):
    distanceTraveled = speedOfVehicle * hour
    print(f"Distance traveled after {hour} hour(s): {distanceTraveled} miles")

#5 
AvgRainfallJanuary = 0
AvgRainfallFebruary = 0
AvgRainfallMarch = 0
AvgRainfallApril = 0
AvgRainfallMay = 0
AvgRainfallJune = 0
AvgRainfallJuly = 0
AvgRainfallAugust = 0
AvgRainfallSeptember = 0
AvgRainfallOctober = 0
AvgRainfallNovember = 0
AvgRainfallDecember = 0

for year in range(1):
    for month in range(1, 13):
        rainfall = float(input(f"Enter the rainfall for month {month} of year {year + 1}: "))
        if month == 1:
            AvgRainfallJanuary += rainfall
        elif month == 2:
            AvgRainfallFebruary += rainfall
        elif month == 3:
            AvgRainfallMarch += rainfall
        elif month == 4:
            AvgRainfallApril += rainfall
        elif month == 5:
            AvgRainfallMay += rainfall
        elif month == 6:
            AvgRainfallJune += rainfall
        elif month == 7:
            AvgRainfallJuly += rainfall
        elif month == 8:
            AvgRainfallAugust += rainfall
        elif month == 9:
            AvgRainfallSeptember += rainfall
        elif month == 10:
            AvgRainfallOctober += rainfall
        elif month == 11:
            AvgRainfallNovember += rainfall
        elif month == 12:
            AvgRainfallDecember += rainfall

print("Average Rainfall for Each Month:")
print(f"January: {AvgRainfallJanuary}")
print(f"February: {AvgRainfallFebruary}")
print(f"March: {AvgRainfallMarch}")
print(f"April: {AvgRainfallApril}")
print(f"May: {AvgRainfallMay}")
print(f"June: {AvgRainfallJune}")
print(f"July: {AvgRainfallJuly}")
print(f"August: {AvgRainfallAugust}")
print(f"September: {AvgRainfallSeptember}")
print(f"October: {AvgRainfallOctober}")
print(f"November: {AvgRainfallNovember}")
print(f"December: {AvgRainfallDecember}")
print(f"Total Rainfall: {(AvgRainfallJanuary + AvgRainfallFebruary + AvgRainfallMarch + AvgRainfallApril + AvgRainfallMay + AvgRainfallJune + AvgRainfallJuly + AvgRainfallAugust + AvgRainfallSeptember + AvgRainfallOctober + AvgRainfallNovember + AvgRainfallDecember) / 12}")
print(f"Average Rainfall: {(AvgRainfallJanuary + AvgRainfallFebruary + AvgRainfallMarch + AvgRainfallApril + AvgRainfallMay + AvgRainfallJune + AvgRainfallJuly + AvgRainfallAugust + AvgRainfallSeptember + AvgRainfallOctober + AvgRainfallNovember + AvgRainfallDecember) / 12}")

#7 

days = int(input("Enter the number of days: "))

daily_pennies = 1
daily_dollars = 0
total_pennies = 0

for day in range(1, days + 1):
    daily_dollars += daily_pennies/100
    print(f"Day {day}: ${daily_dollars:.2f}")
    total_pennies += daily_pennies
    daily_pennies *= 2
    total_dollars = total_pennies / 100
    print(f"Total amount earned after {days} days: ${total_dollars:.2f}")

#9
RisingPerYear =0

for year in range(1, 26):
    RisingPerYear += 1.6
    print(f'Sea level rose {year}: {RisingPerYear:.2f} millimeters')

#12

# Write a program that predicts the approximate size of a population of organisms. The application should prompt the user to enter the starting number of organisms, the average daily population increase (as a percentage), and the number of days the organisms will be left to multiply. For example, assume the user enters the following values:

starting_number = int(input("Enter the starting number of organisms: "))
average_daily_increase = float(input("Enter the average daily population increase (as a percentage): "))
number_of_days = int(input("Enter the number of days the organisms will be left to multiply: "))

population = starting_number
for day in range(1, number_of_days + 1):
    population += population * (average_daily_increase / 100)
    print(f"Day {day}: Population size: {population:.2f}")

#13


