from src.extract import students

final_students = []

for student in students:

    # Handle missing marks
    if student["maths"] == "":
        maths = 0
    else:
        maths = int(student["maths"])

    if student["science"] == "":
        science = 0
    else:
        science = int(student["science"])

    if student["english"] == "":
        english = 0
    else:
        english = int(student["english"])

    # Calculate total and percentage
    total = maths + science + english
    percentage = (total / 300) * 100

    # Assign grade
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "D"

    student_data = {
        "id": student["id"],
        "name": student["name"],
        "maths": maths,
        "science": science,
        "english": english,
        "total": total,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    final_students.append(student_data)