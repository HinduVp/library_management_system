BOOKS_FILE = "books.txt"
LOG_FILE = "log.txt"


def write_log(message):
    with open(LOG_FILE, "a") as file:
        file.write(message + "\n")


def get_next_id():
    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        if len(books) == 0:
            return 101

        last_id = int(books[-1].split(",")[0])
        return last_id + 1

    except:
        return 101


def add_book():
    name = input("Enter Book Name: ")

    book_id = get_next_id()

    with open(BOOKS_FILE, "a") as file:
        file.write(f"{book_id},{name},Available\n")

    write_log(f"Book Added: {name}")

    print("Book Added Successfully")
    print("Book ID:", book_id)


def view_books():
    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        if len(books) == 0:
            print("No Books Found")
            return

        print("\nID, Name, Status")
        print("-" * 40)

        for book in books:
            print(book.strip())

    except:
        print("No Books Found")


def search_book():
    name = input("Enter Book Name: ")

    found = False

    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        for book in books:
            if name.lower() in book.lower():
                print(book.strip())
                found = True

        if not found:
            print("Book Not Found")

    except:
        print("No Books Found")


def issue_book():
    book_id = input("Enter Book ID: ")

    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        updated = []
        found = False

        for book in books:
            parts = book.strip().split(",")

            if parts[0] == book_id and parts[2] == "Available":
                updated.append(f"{parts[0]},{parts[1]},Issued\n")
                found = True
                write_log(f"Book Issued: {parts[1]}")
            else:
                updated.append(book)

        with open(BOOKS_FILE, "w") as file:
            file.writelines(updated)

        if found:
            print("Book Issued Successfully")
        else:
            print("Book Not Available")

    except:
        print("Error")


def return_book():
    book_id = input("Enter Book ID: ")

    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        updated = []
        found = False

        for book in books:
            parts = book.strip().split(",")

            if parts[0] == book_id and parts[2] == "Issued":
                updated.append(f"{parts[0]},{parts[1]},Available\n")
                found = True
                write_log(f"Book Returned: {parts[1]}")
            else:
                updated.append(book)

        with open(BOOKS_FILE, "w") as file:
            file.writelines(updated)

        if found:
            print("Book Returned Successfully")
        else:
            print("Book Not Found")

    except:
        print("Error")


def update_book():
    book_id = input("Enter Book ID: ")
    new_name = input("Enter New Book Name: ")

    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        updated = []
        found = False

        for book in books:
            parts = book.strip().split(",")

            if parts[0] == book_id:
                updated.append(f"{parts[0]},{new_name},{parts[2]}\n")
                found = True
                write_log(f"Book Updated: {new_name}")
            else:
                updated.append(book)

        with open(BOOKS_FILE, "w") as file:
            file.writelines(updated)

        if found:
            print("Book Updated Successfully")
        else:
            print("Book Not Found")

    except:
        print("Error")


def delete_book():
    book_id = input("Enter Book ID: ")

    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        updated = []
        found = False

        for book in books:
            parts = book.strip().split(",")

            if parts[0] == book_id:
                found = True
                write_log(f"Book Deleted: {parts[1]}")
            else:
                updated.append(book)

        with open(BOOKS_FILE, "w") as file:
            file.writelines(updated)

        if found:
            print("Book Deleted Successfully")
        else:
            print("Book Not Found")

    except:
        print("Error")


def available_books():
    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        print("\nAvailable Books")

        for book in books:
            if "Available" in book:
                print(book.strip())

    except:
        print("No Books Found")


def issued_books():
    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        print("\nIssued Books")

        for book in books:
            if "Issued" in book:
                print(book.strip())

    except:
        print("No Books Found")


def total_books():
    try:
        with open(BOOKS_FILE, "r") as file:
            books = file.readlines()

        print("Total Books:", len(books))

    except:
        print("Total Books: 0")


def view_log():
    try:
        with open(LOG_FILE, "r") as file:
            print("\nActivity Log")
            print("-" * 40)
            print(file.read())

    except:
        print("No Activity Found")


while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Update Book")
    print("7. Delete Book")
    print("8. Available Books")
    print("9. Issued Books")
    print("10. Total Books")
    print("11. View Activity Log")
    print("12. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        update_book()
    elif choice == "7":
        delete_book()
    elif choice == "8":
        available_books()
    elif choice == "9":
        issued_books()
    elif choice == "10":
        total_books()
    elif choice == "11":
        view_log()
    elif choice == "12":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")