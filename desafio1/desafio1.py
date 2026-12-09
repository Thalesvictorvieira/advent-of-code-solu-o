lista_original=[]

with open("D:\\DEV\\Python\\Advente of code\\2026\\desafio1\\entrada.txt", "r", encoding="utf-8") as arquivo:
    for i in arquivo:
        lista_original.append(i)        
lista_copia =lista_original

#Eu vou criar uma varialvel que e uma lista, e vou jogar todos os dados dentro dela

lista_copia = lista_original.copy()
lista_repetida = []

for i in range(3):
    numero = max(set(lista_copia),key=lista_copia.count) # numero = 5
    lista_repetida.append(numero)
    lista_copia = [x for x in lista_copia if x != numero] # apaga o numero que mais se repete da lista copia
    
lista_numer_integer = [int(item) for item in lista_repetida] #Remove os \n da lista, deixa so numero inteiros

resultado_final = 1
for i in lista_numer_integer:
   resultado_final *= i #975

print(resultado_final)
   
   
