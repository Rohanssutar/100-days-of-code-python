from caesar_cipher_art import logo

print(logo)

# Version 1
alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def caesar_cipher(original_message, shift_amount, operation):
    cipher_text = ""

    if operation == "decode":
        shift_amount *= -1

    for letter in original_message:
        if letter not in alphabet:
            cipher_text += letter
            continue

        shift_idx = (alphabet.index(letter) + (shift_amount)) % len(alphabet)
        cipher_text += alphabet[shift_idx]

    return cipher_text

run_again = "yes"

while run_again == "yes":
    encrypt_decrypt = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").strip().lower()
    message = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    print(
        f"Top secret, {encrypt_decrypt}d: {caesar_cipher(message, shift, encrypt_decrypt)}"
        )

    run_again = input("Do you want to run the program again? Type 'yes' or 'no':\n").strip().lower()
print("Over and out!🕵️‍♂️")


# #Version 2
# def caesar_cipher(original_message, shift_amount, operation):
#     cipher_text = ""

#     if operation == "decode":
#         shift_amount *= -1

#     for letter in original_message:
#         if letter.isalpha():
#             shift_idx = (ord(letter) - 97 + shift_amount) % 26
#             cipher_text += chr(shift_idx + 97)
#         else:
#             cipher_text += letter
#     return cipher_text

# run_again = "yes"
# while run_again == "yes":
#     encrypt_decrypt = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
#     message = input("Type your message:\n").lower()
#     shift = int(input("Type the shift number:\n"))

#     print(
#         f"Top secret, {encrypt_decrypt}d: {caesar_cipher(original_message=message, shift_amount=shift, operation=encrypt_decrypt)}"
#         )
    
#     run_again = input("Do you want to run the program again? Type 'yes' or 'no':\n").strip().lower()
# print("Over and out!🕵️‍♂️")

