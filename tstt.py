


def isAnagram(s, t):


    letters = list(s)
    if (len(s) > len(t)) or (len(s) < len(t)):
        return False


    for i in range(len(s)):

        if t[i] in letters:
            letters.remove(t[i])
        else:
            return False
        
    return True


    






print(isAnagram("anagram", "nagaram"))