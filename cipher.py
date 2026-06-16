mode = input("Do you want to (e)ncrypt or (d)ecrypt? ").lower()
filename = input("Enter the filename (e.g., message.txt): ")
shift = int(input("Enter the shift number (e.g., 7): "))

if mode == 'd':
    shift = -shift

#reading
file = open(filename, "r")
text = file.read()
file.close()

result = ""

for char in text:
    if char.isalpha():
        
        if char.isupper():
            start = ord('A')  # 65
        else:
            start = ord('a')  # 97
            
        #the cipher
        position = ord(char) - start
        new_position = (position + shift) % 26
        new_char = chr(new_position + start)
        result += new_char
        
    else:
        result += char


output_file = open("output.txt", "w")
output_file.write(result)
output_file.close()

