import mymath
while True:
    print("\n___MYMATH MODULE___")
    print("1.Factorial")
    print("2.Prime Number")
    print("3.Reverse Number")
    print("4.Exit")
    choice=int(input("enter ytour choice:"))

    if (choice==4):
        print("bye....")
        break
    if choice in [1,2,3]:
        n=int(input("enter a number:"))
        if(choice==1):
            print("factorial:",mymath.factorial(n))

        elif(choice==2):
            print("prime number:",mymath.is_prime(n))
        elif(choice==3):
            print("Reverse :",mymath.reverse_number(n))
    else:
        print("Invalid choice")                               