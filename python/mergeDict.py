from typing import Dict

dict1 :Dict[str,int]={"Ayan ":1,"Ajmeri ":2}

dict2 :Dict[str,int]={"Aditi ":1,"Niranjan ":2}

merge =dict1 | dict2 # thi will merge two dictionary
print(merge)