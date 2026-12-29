#this typing help to fix datatye which shall be used by the following list,dict,tuple,union (pre-defined datatype)
#same like java 
from typing import List,Tuple,Dict,Union

#list
list:List[int] ={1,2,3,4,5}

#tuple
tup:Tuple[str,int]=("Alice",13)

# dictionary
dict=Dict[str,int]={"alice",31}

# union 
union : Union[int,str]="Id123"
union=1234 # this is also valid 