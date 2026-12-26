
def display_header():
    print("=" * 55)
    print("          TATA INNOVENT - WEEK 1")
    print("       PROGRAMMING LOGIC PRACTICE HUB")
    print("=" * 55)


def even_odd():
    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print("Result: Even number")
    else:
        print("Result: Odd number")


def number_classifier():
    number = float(input("Enter a number: "))

    if number > 0:
        print("Result: Positive number")
    elif number < 0:
        print("Result: Negative number")
    else:
        print("Result: Zero")


def largest_number():
    print("Enter three numbers:")
    a = float(input("First number: "))
    b = float(input("Second number: "))
    c = float(input("Third number: "))

    if a >= b and a >= c:
        largest = a
    elif b >= a and b >= c:
        largest = b
    else:
        largest = c

    print("Largest number:", largest)


def multiplication_table():
    number = int(input("Enter a number: "))

    print("Multiplication Table")
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)


def sum_natural_numbers():
    number = int(input("Enter a positive integer: "))

    if number <= 0:
        print("Please enter a positive integer.")
        return

    total = 0

    for i in range(1, number + 1):
        total += i

    print("Sum:", total)


def baseline_assessment():
    questions = [
        ("What is the output of 10 % 3?", "1"),
        ("Which keyword is used for a condition?", "if"),
        ("Which loop is commonly used to iterate over a range?", "for"),
        ("What is the result of 5 > 3?", "true"),
        ("Which data type stores whole numbers in Python?", "int")
    ]

    score = 0

    print("\nBASELINE ASSESSMENT")
    print("-" * 40)

    for question, answer in questions:
        print("\n" + question)
        user_answer = input("Your answer: ").strip().lower()

        if user_answer == answer:
            print("Correct!")
            score += 1
        else:
            print("Correct answer:", answer)

    print("\nBaseline Score:", score, "/", len(questions))
    print("Record this score as your Week 1 starting point.")


def main():
    while True:
        display_header()

        print("1. Even or Odd Checker")
        print("2. Positive, Negative or Zero")
        print("3. Largest of Three Numbers")
        print("4. Multiplication Table")
        print("5. Sum of Natural Numbers")
        print("6. Baseline Assessment")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            even_odd()
        elif choice == "2":
            number_classifier()
        elif choice == "3":
            largest_number()
        elif choice == "4":
            multiplication_table()
        elif choice == "5":
            sum_natural_numbers()
        elif choice == "6":
            baseline_assessment()
        elif choice == "7":
            print("Thank you for using the practice hub!")
            break
        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
