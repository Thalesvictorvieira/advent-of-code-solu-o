"""with open("D:\\DEV\\Python\\Advente of code\\2026\\desafio 2\\entrada.txt", "r", encoding="utf-8") as arquivo:
    texto_enorme = arquivo.read().strip()

"""

texto_enorme = "yrogyrrgy"
estrada = "roygbv" * len(texto_enorme)
soma = 0

posicao = 0

for a in texto_enorme:
    for i in enumerate(estrada):
        if i[0] > posicao and a == i[1]:
            soma += i[0] - posicao
            posicao = i[0]   
            break
        

print(soma)
            
           
    
