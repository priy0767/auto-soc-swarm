#question 1==> Comparing the marks of two students in atest .
#  Define a class score with attributes names and marks


class Score:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def compare(self, other):
        if self.marks > other.marks:
            return f"{self.name} has higher marks than {other.name}."
        elif self.marks < other.marks:
            return f"{other.name} has higher marks than {self.name}."
        else:
            return f"{self.name} and {other.name} have the same marks."
        
s1= Score("Alice", 85)
s2= Score("Bob", 90)
result = s1.compare(s2)
print(result)