list=[1,2,2,3,3,3,4,4,43];
f={};

for num in list:
    f[num]=f.get(num,0)+1;

print(f);