class Student:
    #constructor
    def __init__(self,name,course):
        self.name=name
        self.course=course
    #methid
    def introduce(self):
        return (f"My name is {self.name} and i"
                f"study {self.course}")
#create object
student1=Student("Isah","Software engineering")
print(student1.introduce())
