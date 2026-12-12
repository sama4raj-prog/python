import numpy as np

data_type = [("name", "S15"), ("class", int), ("height", float)]

student_details = [
    ("John", 10, 48.9),
    ("Jane", 10, 50.7),
    ("Dave", 11, 60.0)
    ]

students = np.array(student_details, dtype=data_type)
print("Original Array: ", students)

print("Sort by Height")
print(np.sort(students, order='height'))