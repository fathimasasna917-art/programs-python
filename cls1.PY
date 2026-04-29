class student:
    name="sam"
    age=20
    def display_student(self):
        print(self.name)
        print(self.age)


c1=student()
c1.display_student()
c1.name="akhil"
c1.age=21
c1.display_student()