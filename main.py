history_file = "history.txt"

def show_history():
    file = open(history_file, 'r')
    lines = file.readlines()

    if len(lines) == 0:
        print("\n No History Found!")
    else:
        print("\n---HISTORY---\n")
        for line in reversed(lines):
            print(line.strip())
    file.close()


def clear_history():
    file = open(history_file, 'w')
    file.close()
    print("\nHistory Cleared.")


def save_history(equation, result):
    file = open(history_file, 'a')
    file.write(f"{equation} = {str(result)} \n")
    file.close()


def calculate(user_input):
    try:
        result = eval(user_input)

        print("\nResult: ", result)

        save_history(user_input, result)
    except Exception as err:
        print(f"An error accured as {err}")


def main():
    while True:
        print("\n1. Calculation ")
        print("2. History")
        print("3. Clear")
        print("4. Exit")

        choice = input("Enter what you want to do (1-4): ").strip()

        if choice == '1':
            user_input = input("Enter Equation: \n")
            calculate(user_input)
        elif choice == '2':
            show_history()
        elif choice == '3':
            clear_history()
        elif choice == '4':
            print("Good Bye")
            break
        else:
            print("Invalid choice. Try again.\n")

main()