import hashlib

filename = input("Enter the filename to encrypt: ")
verify_choice = input("Add a SHA-256 hash? (yes/no): ")

file = open(filename, "r")
original_text = file.read()
file.close()

hash_header = ""
if verify_choice == "yes":
    # Turn text into bytes, calculate the hash, and add a newline
    text_bytes = original_text.encode("utf-8")
    file_hash = hashlib.sha256(text_bytes).hexdigest()
    hash_header = file_hash + "\n"

# Shift is taken as 3
encrypted_text = ""
for char in original_text:
    if char.isalpha():
        if char.isupper():
            start = 65
        else:
            start = 97
        new_char = chr(((ord(char) - start + 3) % 26) + start)
        encrypted_text = encrypted_text + new_char
    else:
        encrypted_text = encrypted_text + char

final_output = hash_header + encrypted_text

output_file = open("encrypted_output.txt", "w")
output_file.write(final_output)
output_file.close()

print("Done! Check encrypted_output.txt")
