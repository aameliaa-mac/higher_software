password = input("Please enter a secure password: ")

while True:
    if len(password) > 0 and password[0].isupper():
        print("Your password begins with a capital letter. Good!")

        if password[-1] in "#" or password[-1] in "$" or password[-1] in "%":
            print("Your password ends with a symbol. Good!")
            print("This password is secure. Well done.")

        else:
            print("This password is not secure. Try again.")

    else:
        print("This password is not secure. Try again.")

    password = input("Please enter a secure password: ")
