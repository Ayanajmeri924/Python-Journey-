class Employee:
    name="ayan" # this is a class instansts
    salary=1200000

    def getinfo(self): # we always need to give a self in parameter of method in class
        print(f"details: name: {self.name} | salary : {self.salary}");


ayan=Employee()
# ayan.salary=1500000 # this is an object instanst 
# object instanst > class instanst 
#so here object instanst ayan.salary will be overwrite with 1500000 
print(ayan.name," ",ayan.salary)
ayan.getinfo();