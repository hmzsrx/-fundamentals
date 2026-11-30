from day4.problem2 import clean_text

def top_words(text, k):
    clean =  clean_text(text)
    
    dic = {}
    for i in clean.split(" "):
        if i not in dic:
            dic[i] = 0
        dic[i] += 1
    

    

    result = sorted(dic.items(),key=lambda pair: (-pair[1], pair[0]))

    return result[:k]
    
        


fun = top_words("The cat sat on the mat. The cat ran!", 2)
print(fun)