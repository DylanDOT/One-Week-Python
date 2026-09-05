hieght = float(input('Please enter your hieght in cm: '))
wieght = float(input('Please enter your wieght in kg: '))

bmi = wieght / (hieght / 100) ** 2
bmi = round(bmi, 1)

if bmi < 16.0:
    print(f'Your BMI of {bmi} makes you severly underweight')
elif bmi < 18.4:
    print(f'Your BMI of {bmi} makes you underweight')
elif bmi < 24.9:
    print(f'Your BMI of {bmi} makes you healthy')
elif bmi < 29.9:
    print(f'Your BMI of {bmi} makes you overweight')
elif bmi < 34.9:
    print(f'Your BMI of {bmi} makes you obese')
elif bmi < 39.9:
    print(f'Your BMI of {bmi} makes you very obese')
elif bmi > 39.9:
    print(f'Your BMI of {bmi} makes you morbily obese')
else:
    print(f'Your BMI of {bmi} is invalid')
