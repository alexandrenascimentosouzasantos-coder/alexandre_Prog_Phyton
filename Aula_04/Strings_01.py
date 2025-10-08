import os
os.system('cls')

#fução len() - cconta o tamanho da String

texto = "Olá Mundo!"
tamanho = len(texto)

print(f"O tamanho da String {tamanho}")

#texto todo em letra maiscula 
texto_maiusculo = texto.upper()
print((f"O texto em letra maiuscula '{texto_maiusculo}'"))

#texto todo em letra minuscula
texto_minusculo = texto_maiusculo.lower()
print(f"O texto em letra minuscula '{texto_minusculo}'")

#Invertendo a posição da string
texto_invertido = texto[::-1]
print((f"String invertida '{texto_invertido}'"))

 

