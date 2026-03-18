phonebook = []
while True:
    command = input("enter the command(add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("enter name: ")
        phone = input("enter phone number: ")
        phonebook.append({"name":name, "phone":phone})
    elif command == "delete":
        id = int(input("enter id of a number: "))
        phonebook.pop(id)
    elif command == "search":
        name = input("enter name of a searched: ")
        for person in phonebook:
            if person["name"] == name:
                print(f"the person {person["name"]} - {person["person"]}")
                break
        else:
            print("the person is not found")
    elif command == "show":
        for person in phonebook:
            print(f"Name: {person['name']} . Phone: {person['phone']}")
