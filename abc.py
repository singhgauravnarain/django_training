class Person:
    def __init__(self,name,dept):
        self.name=name
        self.dept=dept
    def show(self):
        print(self.name+" "+self.dept)
p=Person("gaurav","CS")
p.show()