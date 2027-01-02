print("who is your favorite superhero?")
print("a. Superman")
print("b. Batman")
print("c. Spider-Man")
print("d. Wonder Woman")      
choice = input("Enter your choice (a/b/c/d): ")
while choice not in ['a', 'b', 'c', 'd']:
    print("Invalid choice. Please select a valid option.")
    choice = input("Enter your choice (a/b/c/d): ") 
if choice == 'a':
    print("You chose Superman!")    
elif choice == 'b':
    print("You chose Batman!")  
elif choice == 'c':
    print("You chose Spider-Man!")  
elif choice == 'd':
    print("You chose Wonder Woman!")
print("The Second question is: What is your favorite color?")
print("a. Red")
print("b. Blue")
print("c. Green")
print("d. Yellow")
color_choice = input("Enter your choice (a/b/c/d): ")
while color_choice not in ['a', 'b', 'c', 'd']:
    print("Invalid choice. Please select a valid option.")
    color_choice = input("Enter your choice (a/b/c/d): ")
if color_choice == 'a':
    print("You chose Red!") 
elif color_choice == 'b':
    print("You chose Blue!")
elif color_choice == 'c':
    print("You chose Green!")
elif color_choice == 'd':
    print("You chose Yellow!")

