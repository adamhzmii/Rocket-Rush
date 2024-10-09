cipherText = input("Ciphertext: ")
plaintext = ""
alphabet = "XYZABCDEFGHIJKLMNOPQRSTUVWXYZABC"
cipherTextPosition = 0

while cipherTextPosition < len(cipherText):
    cipherChar = cipherText[cipherTextPosition]
    alphabetPosition = 0
    
    while cipherChar != alphabet[alphabetPosition]:
        alphabetPosition += 1
    
    alphabetPosition += 3
    plaintext += alphabet[alphabetPosition]
    cipherTextPosition += 1

print(plaintext)