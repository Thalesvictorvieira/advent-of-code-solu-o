from collections import Counter

with open("D:\\DEV\\Python\\Advente of code\\2026\\desafio 2\\entrada.txt", "r", encoding="utf-8") as arquivo:
    texto_enorme = arquivo.read().strip()

estrada = "roygbv"
contagem = Counter(texto_enorme)  # conta quantas cartas de cada cor existem

posicao = 0          # começa no 'r' (índice 0)
distancia_total = 0

# Uma jogada para cada letra do input
for _ in range(len(texto_enorme)):
    # Testa do maior pulo (6) até o menor (1)
    for pulo in [6, 5, 4, 3, 2, 1]:
        # O '% 6' faz o índice voltar para o início depois do 'v'
        proxima_posicao = (posicao + pulo) % 6
        letra = estrada[proxima_posicao]

        # A primeira cor que ainda tiver disponível é a que anda mais
        if contagem[letra] > 0:
            distancia_total += pulo
            contagem[letra] -= 1       # gasta 1 carta dessa cor
            posicao = proxima_posicao  # atualiza onde o robô parou
            break                      # encerra essa jogada e vai para a próxima

print(distancia_total)