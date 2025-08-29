names = ["Tom", "Peter", "Jon"]
numbers = [2,50,9,4,13,15, 20, 1]
cars = ["volvo", "benz"]

def get_first_name(name):
	first_name = cars[0]
	return first_name
first_item = get_first_name(cars)
print(first_item)


def largest_number(number):
	largest_number = numbers[0]
	for number in numbers:
		if number > largest_number:
			largest_number = number
			return largest_number
		else:
			largest_number = largest_number

result = largest_number(numbers)
print(result)
