# Take input for the student that he can attend the exam or not
medical_cause=input("did you have a medical cause or Y or N: ")
# Take intput of the attendance
atten = int(input("enter the attendance of the student: "))

# checking the user input predicting output accordingly

if medical_cause == "Y":  # if the student has a medical cause
     print("You are allowed")
else:
     if atten >=75: # checking the condition 2
          print("Allowed")
     else:
          print("Not allowed")