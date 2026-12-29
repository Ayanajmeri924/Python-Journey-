
#this is same as swtch case like java which was introfuced in python after 3.8 version
#java--> switch-case
#python match-case

def http_status(status):
    match status:
        case 200:
            return "ok"
        case 404:
            return "not found" 
        case 500:
            return "Interna; server error" 
        case _: #default 
            "unknow status"

print(http_status(500))