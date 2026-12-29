class Employee:
    # name="a"
    # salary=None
    # role="d"
    def __init__(self,name,salary,role): # this is a constructor ,it run automatically when object is created 
        '''
        same like java constructor we can pass value here and in java this keyword assign value to class attribute here
        self will do the work in python
        '''
        # print("Im first")
        self.name=name
        self.salary=salary
        self.role=role
    
    # @staticmethod
    def info(self):
        print(f"Details: \nName: {self.name}\nSalary:{self.salary}\nRole:{self.role}")
        # print("Im second")
    
ayan=Employee("Ayan Ajmeri",15000000,"All Kind of Developer")

ayan.info()