books = []

def add_book():
    title = input("book title: ")
    autor = input("author's name: ")
    books.append({"title": title, "author": autor,"available": True})
    print("book added sucessfully!")
def show_books():
    if not books:
        print("No books available.")
        return

    print(" Library Eminem")
    for book in books:
        print(f"title : {book['title']}\n author : {book['author']}\n available: {book['available']}\n")
    print("=" * 18)


def borrow_book():
    borrow = input("book title: ")

    for book in books:
        if book["title"]== borrow:
            if book["available"]:
                book["available"] = False
                print(f"Book '{book['title']}' borrowed successfully.")
            else:
                print("Book is already borrowed.")
            return

    print("Book not found.")


def returne_book():
    return_book = input("book title: ")

    for book in books:
        if book["title"] == return_book:
            if not book["available"]:
                book["available"] = True
                print(f"Book '{book['title']}' returned successfully.")
            else:
                print("Book was not borrowed.")
            return

    print("Book not found.")
def remove_book():
    
    remove_book = input("book title: ")
    for book in books:
        if book["title"] == remove_book:
            books.remove(book)
            print(f"Book '{book['title']}' removed successfully.")
            return
    print("Book not found.")

def main():
    while True:
        print("1 - Add book")
        print("2 - Show books")
        print("3 - Borrow books")
        print("4 - Return book")
        print("5 - Remove book")
        print("6 - Exit")
        try:
         option = int(input("chose an option: "))
         
        except ValueError:
         print("Invalid option. Try again")
         return

        if option == 1:
            add_book()

        elif option == 2:
            show_books()

        elif option == 3:
            borrow_book()

        elif option == 4:
         returne_book()

        elif option == 5:
         remove_book()
        elif option == 6:
            print("Exiting...")
            break
if __name__ == "__main__":
    main()


