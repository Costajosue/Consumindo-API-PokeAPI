# 🐱‍👤 Projeto PokeAPI – Consulta de Pokémon

Este projeto é uma aplicação simples em **Python** que consome a [PokeAPI](https://pokeapi.co/), permitindo ao usuário buscar informações sobre Pokémon a partir do nome informado no terminal.  

O objetivo do projeto é introduzir conceitos de **requisições HTTP**, **consumo de APIs públicas** e **tratamento de dados JSON** de forma prática.

---

## 🚀 Funcionalidades
- Solicita ao usuário o nome de um Pokémon.  
- Faz uma requisição à **PokeAPI** para buscar os dados correspondentes.  
- Valida se o Pokémon existe (`status_code = 200`).  
- Exibe mensagem de sucesso caso encontrado.  
- Permite ao usuário decidir se deseja visualizar o **ID** e o **nome** do Pokémon.  
- Retorna uma mensagem de erro caso o Pokémon não seja encontrado.  

---

## 🛠️ Tecnologias utilizadas
- **Python
- **Biblioteca Requests** para consumo da API  

---

## 📂 Estrutura do código

```python
import requests  # Biblioteca para fazer requisições HTTPs

# Entrada do usuário
usuario = input('Digite o nome do Pokemon desejado: ')

# URL da PokeAPI com interpolação do nome digitado
url = f"https://pokeapi.co/api/v2/pokemon/{usuario}"

# Faz a requisição
resposta = requests.get(url)
dados = resposta.json()  # Converte para dicionário Python

# Verificação do status da resposta
if resposta.status_code == 200:
    print('O nome que você digitou foi encontrado!')
    resposta_sim = input('Você deseja saber o ID do Pokemon? [1=SIM ou 2=NÃO]? ')

    if resposta_sim == '1':
        print("Nome:", dados["name"])
        print("ID:", dados["id"])
    else:
        print('OK! Sem problemas')
else:
    print('O nome que você digitou não foi encontrado!')
