# Take input of number of units consumed from the user
units = int(input("Enter the Number if Units you Consumed:"))

# Check conditions of units consumed
# Then calculate the amount and surcharge accordingly
# surcharge is the tax value

# Check for units less than 50
if(units < 50):
    amount = units * 2.60
    surcharge = 25

# Check for units less than 100
elif(units <= 100):
    amount = 130 + ((units - 100)) * 3.25
    surcharge = 35

# check for units less than or equal to 200
elif(units <= 200):
    amount = 130 + 162.50 + ((units - 100) * 5.26)
    surcharge = 45

# Check for all the cases other than mentioned
# When units consumed are more than 200
total = amount + surcharge
print("\nEletricity Bill = %.2f" %total)