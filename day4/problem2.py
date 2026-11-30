def clean_text(t):
   text = t.casefold()

   for i in ',!.?':
    text = text.replace(i , "")

   return " ".join(text.split())


fun1 = clean_text("  Hello,   WORLD!! ")   # "hello world"
fun2 = clean_text("") 
