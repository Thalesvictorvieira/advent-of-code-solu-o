lista_original=[]
with open("D:\\DEV\\Python\\Advente of code\\2026\\desafio1\\entrada.txt", "r", encoding="utf-8") as arquivo:
    for i in arquivo:
        if i.strip():
            lista_original.append(int(i.strip()))   
        
        
lista_copia = lista_original.copy()


def acha_maior(lista_analisada,quantos_numero_repete):
    """
    Essa função le uma lista e retorna os numeros mais repetidos, voce tem que passar a lista, e a quantidade de numero mais repetidos acha_maior(lista,qnt_repetida)
    """
    lista_repetida = []
    lista_copia = lista_analisada.copy()

    for i in range(quantos_numero_repete):
        numero_mais_repete = max(set(lista_copia),key=lista_copia.count) # numero = 5
        lista_repetida.append(numero_mais_repete)
        lista_copia = [x for x in lista_copia if x != numero_mais_repete] # apaga o numero que mais se repete da lista copia
    
    lista_numer_integer = [int(item) for item in lista_repetida] #Remove os \n da lista, deixa so numero inteiros
    return lista_numer_integer


def acha_menor(lista_analisada,quantos_numero_repete):
    """
    Essa função le uma lista e retorna os numeros menos repetidos, voce tem que passar a lista, e a quantidade de numero mais repetidos acha_maior(lista,qnt_repetida)
    """
    lista_repetida = []
    lista_copia = lista_analisada.copy()

    for i in range(quantos_numero_repete):
        numero_mais_repete = min(set(lista_copia),key=lista_copia.count) # numero = 5
        lista_repetida.append(numero_mais_repete)
        lista_copia = [x for x in lista_copia if x != numero_mais_repete] # apaga o numero que mais se repete da lista copia
    
    lista_numer_integer = [int(item) for item in lista_repetida] #Remove os \n da lista, deixa so numero inteiros
    return lista_numer_integer




def multiplica_lista(lista):
    resultado_final = 1
    for i in lista:
        resultado_final *= i 
    print(resultado_final)

multiplica_lista(acha_maior(lista_copia,3))
multiplica_lista(acha_menor(lista_copia,3))
   
