height=float(input("Enter your height in meters"))
weight=float(input("Enter your weight in kiliogram"))

bmi = weight / (height**2)

print("\nYour BMI is:", round(bmi,2))

if bmi < 18.5:
    print("Catagory: underweight")
    
elif 18.5 <= bmi < 24.9:
    print("Catagory: norml weight")
elif 25 <= bmi < 29.9:
    print("Catagory: overweight")
else:
    print ("Catagory: Obese")    