
def calculate_bmi():
    print("\n================================")
    print("       BMI CALCULATOR")
    print("================================")

    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (meters): "))

        if weight <= 0 or height <= 0:
            print("\nError: Weight and height must be positive!")
            return

        bmi = weight / (height * height)

        print("\n--------------------------------")
        print("Your BMI:", round(bmi, 2))

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obesity"

        print("Your Category:", category)
        print("--------------------------------")

    except ValueError:
        print("\nInvalid input! Please enter numbers only.")


while True:
    print("\n========== MAIN MENU ==========")
    print("1. Calculate BMI")
    print("2. Exit")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        calculate_bmi()

    elif choice == "2":
        print("\nThank you for using BMI Calculator!")
        print("Goodbye!")
        break

    else:
        print("\nInvalid choice! Please select 1 or 2.")
