grades = {
    "Alice": 88,
    "Bob": 74,
    "layla": 97,
    "Japjeet": 81,
}

total = 0
for score in grades.values():
    total += score

average = total / len(grades)
print(f"Class Average: {average:.2f}")

top_student = max(grades, key=grades.get)
bottom_student = min(grades, key=grades.get)


print(f"Top Score: {top_student} ({grades[top_student]})")
print(f"Bottom Scoror: {bottom_student} ({grades[bottom_student]})")

search_name = input("Enter a student's name to look up their grade: ")
result = grades.get(search_name, "sorry, that student was not found in the grade book. ")
print("f"Grade for {search_name}: {result}")
