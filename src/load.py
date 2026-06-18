import json
from src.transform import final_students

output_data = {
    "students": final_students
}

with open("data/output/student_output.json", "w") as file:
    json.dump(output_data, file, indent=4)

print("JSON file created successfully!")