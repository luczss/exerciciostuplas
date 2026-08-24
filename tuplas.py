#exercicios tuplas, string e listas
"""
#1
def conta_caracteres(frase: str) -> int:
   #retorna a quantidade de caracters de uma string
    return len(frase)

frase = input('Digite um texto: ')
quantidade = conta_caracteres(frase)
print(quantidade)
"""
"""
#2
def converte_maiusculo(frase: str) -> str:
    #retorna so q em maiusculo
    return frase.upper()

frase = input('Digite um texto: ')
print(converte_maiusculo(frase))
"""
"""
#3
def quantidade_vogais(frase: str) -> str:
    #retorna so as vogais
    cont =0
    vogais = "aeiou"
    for letra in frase:
        if letra in vogais:
            cont+=1
    return cont
frase = input('Digite um texto: ')
quantidade = quantidade_vogais(frase)
print(f'quantidade de vogais: {quantidade}')
"""
#4
def lista_palavras(texto: str) -> list:
    """Retorne uma lista com as palavras da string"""
    lista = texto.split(' ')
    return lista

texto = input('Texto: ')
print(lista_palavras(texto))
#5
def conta_palavras(texto: str) -> int:
    """Retorne a quantidade de palavras da string"""
    lista = texto.split(' ')
    return len(lista)

texto = input('Texto: ')
print(conta_palavras(texto))
#6
def remove_espacos(texto: str) -> str:
    """Remover os espaços em branco de uma string."""
    return texto.replace(" ", "")


texto = input('Digite o texto: ')
print(remove_espacos(texto))
#7
def maior_menor_media(lista: list) -> tuple:
    """Retorna uma tupla com o maior, menor e média de uma lista"""
    maior = max(lista)
    menor = min(lista)
    media = sum(lista) / len(lista)
    return maior, menor, media          # retorna uma tupla com 3 itens


lista = []
for i in range(10):
    n = int(input('Numero: '))
    lista.append(n)
print(lista)

resultado = maior_menor_media(lista)

print(f'Maior: {resultado[0]}')         # acessa as posições da tupla de retorno da função
print(f'Menor: {resultado[1]}')
print(f'Média: {resultado[2]}')

