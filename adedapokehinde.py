# question 1

def add(a, b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b



print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. divide")
print("5. exit")

option = input("enter your choice:")

num1 = (input("enter your number: "))
num2 =(input("enter your number: "))
while True:
    print("\nOptions: 1. Add Task  2. Remove Task  3. View Tasks  4. Exit")

    try:
        if option == "5":
            print("exit")


        if option == '1':
            print("Result:", add(num1, num2))
        elif option == '2':
            print("Result:", subtract(num1, num2))
        elif option == '3':
            print("Result:", multiply(num1, num2))
        elif option == '4':
            print("Result:", divide(num1, num2))
        else:
            print("Invalid choice")
    except:
        print("enter a valid input ")
    break


# question 2
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break
        ______        # break out of loop
    
    num = int(input("enter your number: "))   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else :
        print("The number is oddd")


# question 3

while True:
    
    age = input("Enter your age (or type exit to quit): ")
    try:
        if age == "exit":
            print("Goodbye!")
            break
        elif age >= "18":
            print("You can vote")
        else:
            print("You cannot vote")
    except ValueError:
        print("Invalid input")