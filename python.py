Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import random
... 
... print("Welcome to Rock-Paper-Scissors!\n")
... print("Winning Rules:")
... print("Rock vs Paper -> Paper wins")
... print("Rock vs Scissors -> Rock wins")
... print("Paper vs Scissors -> Scissors wins\n")
... 
... choices = ["Rock", "Paper", "Scissors"]
... 
... while True:
... 
...     print("Choose an option:")
...     print("1 - Rock")
...     print("2 - Paper")
...     print("3 - Scissors")
... 
...     try:
...         choice = int(input("Enter your choice: "))
...     except ValueError:
...         print("Please enter a valid number.\n")
...         continue
... 
...     while choice < 1 or choice > 3:
...         choice = int(input("Please enter a valid choice (1-3): "))
... 
...     user_choice = choices[choice - 1]
... 
...     print("\nUser choice is:", user_choice)
...     print("Now it's Computer's Turn...")
... 
...     comp_choice = random.randint(1, 3)
...     computer_choice = choices[comp_choice - 1]
... 
...     print("Computer choice is:", computer_choice)
...     print(user_choice, "vs", computer_choice)
... 
...     if choice == comp_choice:
...         print("<== It's a Tie! ==>")
... 
...     elif (
        (choice == 1 and comp_choice == 3) or
        (choice == 2 and comp_choice == 1) or
        (choice == 3 and comp_choice == 2)
    ):
        print("<== User Wins! ==>")

    else:
        print("<== Computer Wins! ==>")

    while True:
        ans = input("\nDo you want to play again? (Y/N): ").lower()

        if ans in ['y', 'n']:
            break

        print("Please enter Y or N.")

    if ans == 'n':
        break

    print()

print("\nThanks for playing!")
SyntaxError: multiple statements found while compiling a single statement

================================================ RESTART: C:/Users/Hp/AppData/Local/Programs/Python/py.py ===============================================
Welcome to Rock-Paper-Scissors!

Winning Rules:
Rock vs Paper -> Paper wins
Rock vs Scissors -> Rock wins
Paper vs Scissors -> Scissors wins

Choose an option:
1 - Rock
2 - Paper
3 - Scissors
Enter your choice: 1

User choice is: Rock
Now it's Computer's Turn...
Computer choice is: Paper
Rock vs Paper
<== Computer Wins! ==>

Do you want to play again? (Y/N): y

Choose an option:
1 - Rock
2 - Paper
3 - Scissors
Enter your choice: 3

User choice is: Scissors
Now it's Computer's Turn...
Computer choice is: Paper
Scissors vs Paper
<== User Wins! ==>

