library = ["AI basics", "Python Basics", "Computer Basics"]
execute = True

def start():
	while execute:
		print("""
1. Display Books
2. Add Books
3. Borrow Books
4. Return Books
5. List of Borrowed books
6. Names of students that Borrowed Books
7. Exit
		""")
		user_choice = int(input(""))
		call_function(user_choice)

def call_function(user_choice):
	if user_choice == 1:
		display_books()
	elif user_choice == 2:
		add_books()
	elif user_choice == 3:
		borrow_books()
	elif user_choice == 4:
		return_books()
	elif user_choice == 5:
		list_of_borrowed_books()
	elif user_choice == 6:
		names_of_students()
	elif user_choice == 7:
		exit()
	else:
		print("Invalid input")

def display_books():
	if len(library) != 0:
		for book in library:
			print(book)
	else:
		print("No books in the Library")
def add_books():
	book_name = input("Book to add\n")
	if book_name in library:
		print("Book already exist")
	else:
		library.append(book_name)

def exit():
	print("Goodbye")
	
start()
