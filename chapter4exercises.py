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
speedOfVehicle = float(input("Enter the speed of the vehicle in miles per hour: "))
hoursTraveled = int(input("Enter the number of hours traveled: "))

for hour in range(1, hoursTraveled + 1):
    distanceTraveled = speedOfVehicle * hour
    print(f"Distance traveled after {hour} hour(s): {distanceTraveled} miles")