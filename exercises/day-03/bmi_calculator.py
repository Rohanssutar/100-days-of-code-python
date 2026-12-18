weight = 85
height = 1.85

bmi = round(weight / (height ** 2), 2)

if bmi < 18.5:
    print(f"Your BMI is {bmi} and you're underweight")
elif bmi < 25:
    print(f"Your BMI is {bmi} and you're normal weight")
else:
    print(f"Your BMI is {bmi} and you're overweight")