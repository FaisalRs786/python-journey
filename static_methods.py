# static method are methods that belong to a class rather then instance of class they are defined using the @staticmethod decorator and donot have access to the instance of class (ie: self)
# example
class math:
    @staticmethod
    def add(a,b):
        return a+b

obj = math()
print(math.add(1,2))