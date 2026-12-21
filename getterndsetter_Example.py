'''
ask 3: Student Marks Management
Intermediate Real-time scenario: A college application manages student marks. Requirements:
● Create a Student class.
● Private variable __marks.
● Getter to display marks.
● Setter to update marks.
● Marks must be between 0 and 100.
● Deleter to delete marks.
Expected output:
Student Marks: 85
Updated Marks: 95
Invalid Marks: Marks deleted
'''

class Student:
    def __init__(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Enter valid Marks")

    def get_marks(self):
        return f'Student Marks: {self.__marks}'

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            return f"Updated Marks: {self.__marks}"
        else:
            return "Enter valid Marks"

    def delete_marks(self):
        if hasattr(self, '_Student__marks'):
            del self.__marks
            return "Invalid Marks: Marks deleted"
        else:
            return "Marks already deleted"


s1 = Student(85)
print(s1.get_marks())

print(s1.set_marks(95))

print(s1.delete_marks())
