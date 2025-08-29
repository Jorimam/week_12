score = float(input("Enter score\n"))

def grading(score):
	#score = float(input("Score:\n>>>"))
	if score >= 70 and score <= 100:
		print("A")
	elif score >= 65 and score < 70:
		print("B")
	elif score >= 60 and score < 65:
		print("C")
	elif score >= 50 and score < 60:
		print("D")
	elif score >= 40 and score < 50:
		print("E")
	elif score >= 0 and score < 40:
		print("F")
	else:
		print("Invalid input")
grading(score)

