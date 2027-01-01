books = [
    {
        "title": "Siddartha",
        "author": "Herman Hesse",
    },
    {
        "title": "Harry Potter",
        "author": "JK Rowling",
    },
    {
        "title": "Metamorphosis",
        "author": "Franz Kafka",
    }]

def check_if_books_exist(book_name):

    if any(book.get("title") == book_name.title() for book in books):
        print("check_if_books_exist == True\n")
        return True
    else:
        print("check_if_books_exist == False\n")
        return False


def add_book(book_name, author):

    if not check_if_books_exist(book_name): ## False
        books.append({"title": book_name.title(), "author": author.title()})
        print(f"Added {book_name.title()} to the list.")
    else:
        print(f"Book {book_name.title()} already exists.")

def delete_book(book_name):

    if check_if_books_exist(book_name):
        for book in books:
            if book["title"] == book_name.title():
                books.remove(book)
        print(f"Removed {book_name.title()} from the list.")
    else:
        print(f"Book {book_name.title()} does not exist.")



add_book("Little Prince", "Antoine de Saint-Exupery") # Test if adding works
add_book("Little Prince", "") # Test to add same title again
delete_book("harry potter") # Test deleting a book that exists
delete_book("1900") # Test deleting a book that doesnt exist
print(books)
