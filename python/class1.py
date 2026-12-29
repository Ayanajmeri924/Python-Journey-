class Employee:
    name="ayan" # this is a class attribute
    salary=1200000

    def getinfo(self): # we always need to give a self in parameter of method in class
        print(f"details: name: {self.name} | salary : {self.salary}");

    @staticmethod
    def greet() :
        '''
        if we dont want to take self in parameter then we can decleare above method @staticmethod this mean that this is not a part of object 
        '''
        print("Namaste!")


ayan=Employee()
# ayan.salary=1500000 # this is an object attribute 
# object instanst > class instanst 
#so here object instanst ayan.salary will be overwrite with 1500000 
print(ayan.name," ",ayan.salary)
ayan.getinfo();
ayan.greet()