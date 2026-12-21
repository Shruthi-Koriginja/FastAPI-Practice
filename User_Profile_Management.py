'''
Task 5: User Profile Management Advanced Real-time scenario:
A software application allows users to manage their profiles.
Requirements:
● Create a User class.
● Private variables __username, __email, __mobile.
● Create getters for all three.
● Create setters with validations:
○ Username must not be empty.
○ Email must contain @.
○ Mobile number must contain exactly 10 digits.
● Create a deleter for the mobile number.
● Display updated profile details.
Expected output:
Username: Ravi
Email: ravi@gmail.com
Mobile: 9876543210
Updated Email: ravi123@gmail.com
Invalid Mobile Number
Mobile Number Deleted
'''

class User:
    def __init__(self, username,email,mobile):
        self.__username=username
        self.__email=email
        self.__mobile=mobile
    def get(self):
        return f"username: {self.__username}"
    def get1(self):
        return f"email: {self.__email}"
    def get2(self):
        return f"mobile: {self.__mobile}"

    def set(self,username):
        if username!="":
            self.__username=username
        else:
            return "Invalid Username"
    def set1(self,email):
        if  "@" in email:
            self.__email=email
        else:
            return "Invalid Email"

    def set2(self,mobile):
        if mobile.isdigit() and len(mobile) == 10:
            self.__mobile=mobile
        else:
            return "Invalid Mobile Number"

    def del1(self):
        del self.__mobile
        return "Mobile Number Deleted"


    def display(self):
        print("Username:", self.__username)
        print("Email:", self.__email)
        print("Mobile:", self.__mobile)


a = User("Ravi", "ravi@gmail.com", "9876543210")
print(a.get())
print(a.get1())
print(a.get2())
a.set1("ravi123@gmail.com")
print("Updated ", a.get1())
#print(a.set2("12345"))
#print(a.del1())
a.display()
