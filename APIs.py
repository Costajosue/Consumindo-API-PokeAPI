# Projeto de uma APi (Pokeapi)

import requests # importando a biblioteca requests 

print('SEJA BEM VINDO! ')
usuario = input('Digite o nome do Pokemon desejado: ')


url = f"https://pokeapi.co/api/v2/pokemon/{usuario}" # URl da APi

resposta = requests.get(url) # Fazendo um requisição na API 

dados = resposta.json() # Convertendo para JSON (um dicionário Python)

if resposta.status_code == 200: 
    print('O nome que voce digitou foi encontrado!')
    resposta_sim = input('Voce deseja saber o id do Pokemon? [1=SIM Oou 2=NÂO]?')

    if resposta_sim == '1':
        print("Nome:", dados["name"])
        print("ID:", dados["id"])
    else:
        print('OK! Sem problemas')
else:
    print('O nome que voce digitou não encontrado!')