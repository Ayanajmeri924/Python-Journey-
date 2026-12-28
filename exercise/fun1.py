
def rem(l,word):
    n=[]
    for i in l:
        if not(i==word): 
            n.append(i.strip(word)); # strip mean to remove that word from a string
    return n;


l=["Ayan","Ajmeri","rohan","an"]
print(rem(l,"an"));