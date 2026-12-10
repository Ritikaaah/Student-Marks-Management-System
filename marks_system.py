# marks_system.py
def get_student_data():
    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")
    subjects = ["Maths", "Physics", "Computer Science"]
    marks = {}

    for sub in subjects:
        score = float(input(f"Enter marks for {sub} (out of 100): "))
        marks[sub] = score

    return name, roll_no, marks

def calculate_results(marks):
    total = sum(marks.values())
    average = total / len(marks)
    status = "PASS" if all(m >= 35 for m in marks.values()) else "FAIL"
    return total, average, status

def display_report(name, roll_no, marks, total, average, status):
    print("\n" + "=" * 35)
    print("       STUDENT RESULT CARD")
    print("=" * 35)
    print(f"Name    : {name}")
    print(f"Roll No : {roll_no}")
    print("-" * 35)
    for sub, score in marks.items():
        print(f"{sub:<20}: {score:.2f}")
    print("-" * 35)
    print(f"Total Marks         : {total:.2f} / {len(marks)*100}")
    print(f"Average             : {average:.2f}%")
    print(f"Result              : {status}")
    print("=" * 35)

if __name__ == "__main__":
    name, roll_no, marks = get_student_data()
    total, average, status = calculate_results(marks)
    display_report(name, roll_no, marks, total, average, status)