def is_palindrome(w):
    w = w.lower()
    w = "".join(w.split())
    
    l = ""

    for i in w:
        l = i + l

    
        
    if w == l:
        return True 
    else:
       return  False
fun1 = is_palindrome("Race car")   # True
fun2 = is_palindrome("hdxpert")    
# False#
print(fun1)
print(fun2)