l=[1,2,3,4,5,5]

square = lambda x:x*x
#this help to iterate and assign valuue to square of lambda
sqlist=map(square,l)

print(list(sqlist)) # also convert it into list 

'''
Concept	Purpose
lambda-->Creates an anonymous function

map()-->Transforms every element
example: names = ["ayan", "rahul", "amit"]

result = map(str.upper, names)

print(list(result))
## output: ['AYAN', 'RAHUL', 'AMIT']

filter()-->Selects elements using a condition
eg: names = ["Ayan", "Rahul", "Alexander", "Amit", "Shushan"]

result = filter(lambda name: len(name) > 4, names)

print(list(result))
## output: ['Rahul', 'Alexander', 'Shushan']

#### this is a combinr=ed exale for both map and filer together 
here filter operate first then pass the value to ma and map will erform the operation and lambda will return that value 

eg-->nums = [1, 2, 3, 4, 5, 6]

result = map(
    lambda x: x * x,
    filter(lambda x: x % 2 == 0, nums)
)

print(list(result))
output: [4, 16, 36] 

'''

