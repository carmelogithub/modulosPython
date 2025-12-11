import string

texto="En un lugar de la mancha"

ascii =string.ascii_letters

print(ascii)

resultado=all(char in string.ascii_letters for char in texto)
print(resultado)