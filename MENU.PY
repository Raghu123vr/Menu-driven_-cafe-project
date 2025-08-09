def menu():
    print("Welcome to the cafe")
    print("1. tea-20")
    print("2. coffe-20")
    print("3. bru-20")
    print("4. Exit")

while True:
    menu()
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        print("You selected tea")
        enter=int(input("select number of  tea you want : "))
        print(f"you ordered {enter} tea and you need to pay the amount of ₹ {enter*20} ")
    elif choice == '2':
        print("You selected coffe")
        enter1=int(input("select number of coffe  you want : "))
        print(f"you ordered {enter1} coffe and you  need to pay the amount of ₹ {enter1*20} ")
    elif choice == '3':
        print("You selected bru")
        enter3=int(input("select number of bru  you want : "))
        print(f"you ordered {enter3} bru and you need to pay the amount of ₹ {enter3*20} ")
    elif choice == '4':
        print("Exit")
        break
    else:
        print("Invalid choice. Please try again.")
    
    
    

        
    
