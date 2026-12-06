class Student:
    def __init__(self, name, math):
        self.name = name
        self.math = math

    def show(self):
        print(self.name,"的分数",self.math)
s1=Student("张三",88)
s2 = Student("李四", 55)
s1.show()
s2.show()
