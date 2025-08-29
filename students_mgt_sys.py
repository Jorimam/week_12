students = {}
#the start function used to initialize the program
def start():
	while True:
		print("""
1. Add student
2. Delete student
3. Update student record
4. Get student
5. Displays all students
6. Search student
7. Count students
8. Filter by age
		""")
		user_choice = int(input(""))
		if user_choice == 1:
			add_student()
		elif user_choice == 2:
			delete_student()
		elif user_choice == 3:
		
			print("""
1. Update name
2. Update age
3 update Department
			""")
			update()
		elif user_choice == 4:
			get_student()
		elif user_choice == 5:
			display_db()
		elif user_choice == 6:
			search_student_by_name()
		elif user_choice == 7:
			count_students()
		elif user_choice == 8:
			filter_by_age()
		else: 
			print("Invalid input")
#Get student function to retrieve a students information
def get_student():
	student_id = int(input("Enter Id of student you wish to view\n"))
	if student_id in students:
		print(students[student_id])
	else:
		print("Id does not exist")
def display_db():
	print(students)
def update():
	update_choice = int(input(""))
	if update_choice == 1:
		student_id = int(input("Enter Id of the name you want to update\n"))
		if student_id in students:
			name_update = input("Enter new name\n")
			students[student_id]["Name"] = name_update
			print(students)
		else:
			print("Id not found")
	elif update_choice == 2:
		student_id = int(input("Enter Id of the student whose age you want to update\n"))
		if student_id in students:
			new_age = int(input("Enter new age\n"))
			students[student_id]["Age"]= new_age
			print(students)
		else:
			print("Id not found")
		

	elif update_choice == 3:
		student_id = int(input("Enter Id of student whose department you want to update\n "))
		if student_id in students:
			new_dept = input("Enter new Department\n")
			students[student_id]["dept"] = new_dept
			print(students)
		else:
			print("Id not found")
	else:
		print("Invalid Input")
		

def add_student():
	key_gen = len(students) + 1
	name = input("Enter name\n")
	age = int(input("Enter Age\n"))
	dept = input("Enter department\n")
	students[key_gen] = {"Name": name, "Age": age, "Department": dept}
	print(students)
def delete_student():
	student_id = int(input("Enter student's Id you want to delete\n"))
	if student_id in students:
		del students[student_id]
		print(f"Student with {student_id} successfully deleted")
		print(students)
	else:
		print("Id does not exist")
def search_student_by_name():
	student_name = input("Enter name you want to search\n").lower()
	for student in students:
		if student_name ==  students[student]["Name"]:
			print(students[student])
def count_students():
	count = len(students)
	print(f"There are {count} records in the database")
def filter_by_age():
	check_age = int(input("Enter an age\n"))
	for student in students:
		if students[student]["Age"] > check_age:
			print(students[student])
start()

