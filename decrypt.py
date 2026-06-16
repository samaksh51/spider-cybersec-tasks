text = "Wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj. Fubswrjudskb lv wkh duw ri zulwlqj dqg vroylqj frghv."

for shift in range(26):
    decrypted = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                start = 65
            else:
                start = 97
            new_char = chr(((ord(char) - start - shift) % 26) + start)
            decrypted = decrypted + new_char
        else:
            decrypted = decrypted + char
    print(shift, decrypted)
    
#the problem with this code is that it is pure brute force and gives the output for every
#possibility and doesnt know when to stop

#the top 3 answers would be shift=3 and then any shift is possible becaue they are all at an
#equal level of gibberish
