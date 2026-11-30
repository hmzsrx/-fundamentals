def to_number(value):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            raise ValueError("Invalid number")




fun1 = to_number("42")    
# # 42
fun2 = to_number("3.5")   # 3.5
# fun3 = to_number("abc")   # None
# fun4 = to_number("")


print(fun1)
print(fun2)
# print(fun3)
# print(fun4)