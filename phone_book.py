phonebook = []
while True:
    command = input("enter the command(add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("enter name: ")
        phone = input("enter phone number: ")
        phonebook.append({"name":name, "phone":phone})