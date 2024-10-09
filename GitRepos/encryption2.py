plaintext = input("Plaintext:")
cipherText = ""
plaintextPosition = 0
while plaintextPosition< len(plaintext) :
    plaintextChar = plaintext[plaintextPosition]
    ASCIIValue = ord(plaintextChar)
    ASCIIValue -= 3
    cipherText += chr(ASCIIValue)
    plaintextPosition += 1

print (cipherText)
