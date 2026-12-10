def get_student_data():
    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")
    subjects = ["Maths", "Physics", "Computer Science"]
    marks = {}

    for sub in subjects:
        score = float(input(f"Enter marks for {sub} (out of 100): "))
        marks[sub] = score

    return name, roll_no, marks

if __name__ == "__main__":
    name, roll_no, marks = get_student_data()
    print(f"\nRecorded marks for {name} ({roll_no}): {marks}")