
f=open("C:/Users/Konan/Downloads/7th Sem/python2026/python/file.txt")

data=f.read()
l=[]
# for i in data: # this will store character 
#     l.append(i)

'''
example
['h', 'i', ' ', 't', 'h', 'i', 's', ' ', 'i', 's', ' ', 'a', ' ', 'd', 'e', 'm', 'o', ' ', 'f', 'i', 'l', 'e', ' ', 'c', 'r', 'e', 'a', 't', 'e', 'd', ' ', 'b', 'y', ' ', 'm', 'e', ' ', '(', 'A', 'y', 'a', 'n', ')', ' ', 't', 'o', ' ', 'c', 'h', 'e', 'c', 'k', ' ', 'h', 'o', 'w', ' ', 'p', 'y', 't', 'h', 'o', 'n', ' ', 'a', 'c', 'c', 'e', 's', 's', ' ', 't', 'h', 'e', ' ', 'f', 'i', 'l', 'e', ' ', 'u', 's', 'i', 'n', 'g', ' ', 'o', 'p', 'e', 'n', '(', ')', ' ', 'k', 'e', 'y', 'w', 'o', 'r', 'd', '\n', 't', 'h', 'a', 'n', 'k', ' ', 'y', 'o', 'u', '\n']
'''

l=data.split();
print(data);
print(l)

f.close() # always close file after use
