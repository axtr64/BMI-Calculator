# Define a function to get a valid numeric input
def get_numeric_input(prompt):
    while True:
        user_input = input(prompt)
        if user_input.isnumeric():
            return float(user_input)
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid numeric value.")

# Input height, weight, and gender
height = get_numeric_input("Enter your height in meters: ")
weight = get_numeric_input("Enter your weight in kilograms: ")

flag = True

while flag:
    gender = input("Enter your gender (Male[M] or Female[F]): ").lower()
    if gender in ["male", "m", "female", "f"]:
        break
    else:
        print("Invalid input for gender. Please enter male or female.")
        again = input("Try Again? Y or N ").lower()
        if again == 'y':
            continue
        elif again == 'n':
            flag = False
        else:
            print("Invalid Input!")

if not flag:
    exit()

# Calculate body mass index (BMI)
#Calculate body mass index (BMI)
if gender == "male" or gender == "m":
    bmiScore = (weight * 100 / (height ** 2) * 100)
elif gender == "female" or gender == "f":
    bmiScore = (1.2 * weight * 100 / (height ** 2) * 100)

#Print the result
print("Your BMI is:", bmiScore)

# Check if the person is underweight, healthy, not healthy or unhealthy
if bmiScore < 18.5:
    print("You are underweight.")
elif 18.5 <= bmiScore < 25:
    print("You are healthy.")
elif 25 <= bmiScore < 30:
    print("You are overweight.")
else:
    print("You are obese.")

