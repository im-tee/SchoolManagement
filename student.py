# class Student:
#     def __init__(self, name, age, email, marks):
#         self.name = name
#         self.age = age
#         self.email = email
#         self._marks = marks
#
#     def get_marks(self):
#         return self._marks
#
#     def set_marks(self, marks):
#         if marks >=0 and marks <=100:
#             self._marks = marks
#         else:
#             print("Invalid Input!")
#     def calculate_fees(self):
#         return 0
#
#
# # Regular student pays full fees
# class RegularStudent(Student):
#     def __init__(self, name, fees):
#         super().__init__(name)
#         self.fees = fees
#
#     def calculate_fees(self):
#         return self.fees

# # Scholarship student gets 10% discount
# class ScholarshipStudent(Student):
#     def __init__(self, name, fees):
#         super().__init__(name)
#         self.fees = fees
#
#     def calculate_fees(self):
#         return self.fees * 0.1
class Student:
    def __init__(self, name, age, email, marks):
        self.name = name
        self.age = age
        self.email = email
        self.__marks = marks
        self.bonus = 0
        self.total = 0
        self.status = ""
        self.grade = ""
        self.fees = 0


    def get_marks(self):
        return self.__marks


    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid mark!")

    # Calculate bonus, total, pass/fail, grade
    def calculate_results(self):
        self.bonus = self.__marks * 0.10
        self.total = self.__marks + self.bonus
        self.status = "Passed" if self.total >= 50 else "Failed"

        if 80 <= self.total <= 100:
            self.grade = "A"
        elif 70 <= self.total <= 79:
            self.grade = "B"
        elif 60 <= self.total <= 69:
            self.grade = "C"
        elif 50 <= self.total <= 59:
            self.grade = "D"
        else:
            self.grade = "Fail"

    # Polymorphism
    def calculate_fees(self):
        return self.fees


# Child classes for polymorphism
class RegularStudent(Student):
    def __init__(self, name, age, email, marks, fees):
        super().__init__(name, age, email, marks)
        self.fees = fees

    def calculate_fees(self):
        return self.fees


class ScholarshipStudent(Student):
    def __init__(self, name, age, email, marks, fees):
        super().__init__(name, age, email, marks)
        self.fees = fees

    def calculate_fees(self):
        return self.fees * 0.10
