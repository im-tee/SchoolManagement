# # main.py
# from student import RegularStudent, ScholarshipStudent
# from validation import validate_email
#
# students = []
#
# for i in range(3):
#     print(f"\nStudent {i + 1}")
#
#     name = input("Name: ")
#
#     # Email validation loop
#     while True:
#         email = input("Email: ")
#         if validate_email(email):
#             break
#         else:
#             print("Invalid email! Please enter again.")
#
#     age = input("Age: ")
#     marks = float(input("Marks: "))
#     fees = float(input("Fees: "))
#
#     st_type = input("Type (regular/scholarship): ").lower()
#
#     if st_type == "scholarship":
#         s = ScholarshipStudent(name, age, email, marks, fees)
#     else:
#         s = RegularStudent(name, age, email, marks, fees)
#
#     s.calculate_results()
#     students.append(s)
#
# # Display all student records
# print("\n--- All Student Records ---")
# for s in students:
#     print(f"Name: {s.name}, Age: {s.age}, Email: {s.email}, "
#           f"Marks: {s.get_marks()}, Bonus: {s.bonus}, Total: {s.total}, "
#           f"Status: {s.status}, Grade: {s.grade}, Fees to pay: {s.calculate_fees()}")
from student import RegularStudent, ScholarshipStudent
from validation import validate_email, validate_phone

students = []

for i in range(3):
    print(f"\n Enter details for Student {i + 1} ")

    name = input("Name: ")

    # Age validation
    while True:
        try:
            age = int(input("Age: "))
            if age <= 0:
                raise ValueError("Invalid age! Age must be positive.")
            break
        except ValueError as ve:
            print("Invalid age:", ve)

    # Email validation
    while True:
        email = input("Email: ")
        if validate_email(email):
            break
        else:
            print("Invalid email format! Try again.")

    # Phone validation
    while True:
        phone = input("Phone (+254 or 0 start, 9 digits): ")
        if validate_phone(phone):
            break
        else:
            print("Invalid phone number! Try again.")

    # Marks validation
    while True:
        try:
            marks = float(input("Marks: "))
            if not 0 <= marks <= 100:
                raise ValueError("Marks must be between 0 and 100.")
            break
        except ValueError as ve:
            print("Invalid marks:", ve)

    # Fees input
    while True:
        try:
            fees = float(input("Fees: "))
            if fees < 0:
                raise ValueError("Fees must be positive.")
            break
        except ValueError as ve:
            print("Invalid fees:", ve)

    # Student selection
    while True:
        st_type = input("Type (regular/scholarship): ").lower()
        if st_type in ["regular", "scholarship"]:
            break
        else:
            print("Invalid type! Enter 'regular' or 'scholarship'.")

    # student object
    if st_type == "scholarship":
        s = ScholarshipStudent(name, age, email, marks, fees)
    else:
        s = RegularStudent(name, age, email, marks, fees)

    # Calculate results
    s.calculate_results()

    # Append to students list
    students.append(s)

# Display all student records
print("\nAll Student Records")
for s in students:
    print(f"Name: {s.name}, Age: {s.age}, Email: {s.email}, Phone: {phone}, "
          f"Marks: {s.get_marks()}, Bonus: {s.bonus}, Total: {s.total}, "
          f"Status: {s.status}, Grade: {s.grade}, Fees to pay: {s.calculate_fees()}")
