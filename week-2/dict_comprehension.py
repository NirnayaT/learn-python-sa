students = [
    "ram",
    "shyam",
    "sita",
    "gita",
    "hari"
]

scores = [
    49,69,65,65,56
]

# dict_comp = {student: "PASS" for student, score in zip(students,scores) if score > 50}
dict_comp = {student: "PASS" if score > 50 else "FAIL"  for student, score in zip(students,scores)}
print(dict_comp)