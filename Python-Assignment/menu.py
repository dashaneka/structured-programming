import math
import string


def process_text():
    text = input("Enter a sentence: ")
    letters = "deiagboDEIAGBO"
    count = 0
    cleaned_words = []

    for word in text.split():
        # Count matches before removing any letters.
        original = word.strip(string.punctuation).lower()
        if original.startswith("g") and original.endswith("s"):
            count += 1

        # Stop removing letters at the first one outside the set.
        cleaned = word.lstrip(letters)
        if cleaned:
            cleaned_words.append(cleaned)

    print("Matching words:", count)
    print("Modified text:", " ".join(cleaned_words))


def solve_quadratic():
    print("Solve ax² + bx + c = 0")
    a = float(input("a = "))
    if a == 0:
        print("A quadratic equation needs a nonzero value for a.")
        return

    b = float(input("b = "))
    c = float(input("c = "))
    discriminant = b ** 2 - 4 * a * c

    if discriminant > 0:
        root = math.sqrt(discriminant)
        print("x1 =", (-b + root) / (2 * a))
        print("x2 =", (-b - root) / (2 * a))
    elif discriminant == 0:
        print("Repeated root:", -b / (2 * a))
    else:
        real = -b / (2 * a)
        imaginary = math.sqrt(-discriminant) / (2 * abs(a))
        print(f"x1 = {real} + {imaginary}i")
        print(f"x2 = {real} - {imaginary}i")


def average_odd_indexes():
    values = input("Enter 10 numbers separated by spaces: ").split()
    if len(values) != 10:
        print("Please enter exactly 10 numbers.")
        return

    numbers = []
    for value in values:
        numbers.append(float(value))

    # Start at index 1 and move two places at a time.
    selected = numbers[1::2]
    average = sum(selected) / len(selected)
    print("Values at indexes 1, 3, 5, 7, 9:", selected)
    print("Average:", average)


def main():
    while True:
        print("\n--- Main Menu ---")
        print("1. Process text")
        print("2. Solve a quadratic equation")
        print("3. Average values at odd indexes")
        print("4. Exit")
        choice = input("Choose 1-4: ").strip()

        try:
            if choice == "1":
                process_text()
            elif choice == "2":
                solve_quadratic()
            elif choice == "3":
                average_odd_indexes()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 4.")
        except ValueError:
            print("Please enter valid numbers and try again.")


if __name__ == "__main__":
    main()
