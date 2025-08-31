HISTORY_FILE = "history.txt"

def show_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()
            if not lines:
                print("No history found!")
            else:
                for line in reversed(lines):
                    print(line.strip())
    except FileNotFoundError:
        print("No history found!")

def clear_history():
    with open(HISTORY_FILE, 'w') as file:
        pass
    print('History cleared.')

def save_to_history(equation, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(equation + " = " + str(result) + "\n")

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Use format: number operator number (e.g. 8 + 8)")
        return

    try:
        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                print("Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            print("Invalid operator. USE ONLY + - * /.")
            return

        if result == int(result):
            result = int(result)

        print("Result:", result)
        save_to_history(user_input, result)

    except ValueError:
        print("Invalid number format.")

def main():
    print('--- Simple Calculator ---')
    print('Type: [number operator number] (e.g., 3 + 2)')
    print('Or use commands: history, clear, exit')

    while True:
        user_input = input("Enter calculation or command: ").strip().lower()
        if user_input == 'exit':
            print("Goodbye!")
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculate(user_input)

main()
