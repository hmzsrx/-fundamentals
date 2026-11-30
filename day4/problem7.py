def parse_line(text):
    
    new = text.split(",")
    return new


fun1 = parse_line("1009, West ,Keyboard,abc,3500")   # ["1009", "West", "Keyboard", "abc", "3500"]
fun2 = parse_line("1003,East,Monitor,,28000")         #"Monitor", "", "28000"]

print (fun1)
print(fun2)