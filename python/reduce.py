'''
to used reduce we need to import functools 
from functool import reduce

'''
from functools import reduce
l=[1,2,3,4,5]

def sum(a,b):
    return a+b

print(reduce(sum,l)) # reduce(function,list)

'''
reduce() repeatedly applies a function to elements and accumulates the result until only one value remains.
examle:
from functools import reduce

nums = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, nums)

print(result)
## outut : 15
'''