contato = {"nome": "Ana Souza",
           "telefone": "61 99999-0000",
           "email": "ana@gmail.com"
}

print(contato['telefone'])
print(contato['nome'])

contato["telefone"] = "61 90888-9999" # altera um valor existente
contato["cidade"] = "Taguatinga" #      adiciona um chave
del contato["email"] #                  remove a chave e o valor

print(contato)

# Percorre um dicionario
for chave in contato:
    print(chave, ":", contato[chave])