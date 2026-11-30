import string
def capitalise_words(text):

    l =  [
    'a','A', 'b', 'B', 'c', 'C', 'd', 'D', 'e', 'E',
    'f', 'F', 'g', 'G', 'h', 'H', 'i', 'I', 'j', 'J',
    'k', 'K', 'l', 'L', 'm', 'M', 'n', 'N', 'o', 'O',
    'p', 'P', 'q', 'Q', 'r', 'R', 's', 'S', 't', 'T',
    'u', 'U', 'v', 'V', 'w', 'W', 'x', 'X', 'y', 'Y',
    'z', 'Z']

 
    result = []

    for word in text.split():

        for j in range(0, len(l), 2):
            if word[0] == l[j]:
                word = l[j + 1] + word[1:]
                break

        result.append(word)

    return " ".join(result)


    


fun = capitalise_words("learn python daily")

print(fun)