class student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks
    def get_marks(self):
        print("the student name is",self.name,"marks",self.marks)

s1=student("saravana",23,98)
s2=student("ganesh",24,89)
s1.get_marks()
s2.get_marks()        