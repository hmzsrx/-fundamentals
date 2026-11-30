def receipt_line(item, qty, price):
    if qty < 0 or price < 0:
        raise ValueError ("invalid value")

    return f"{item} X{qty} = {qty * price:.2f}"

fun1 = receipt_line("Mouse", 3, 1200)   # "Mouse x3 = 3600.00"
fun2 = receipt_line("Pen", 2, 12.5)

print(fun1)
print(fun2)