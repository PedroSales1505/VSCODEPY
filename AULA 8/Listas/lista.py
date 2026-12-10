# Lista
cidades = ['Brasília', 'Goiânia', 'Recife', 'Maceió', 'São Paulo', 'João Pessoa', 'Natal']


print(cidades)
print(cidades[0]) # primeiro
print(cidades[-1]) # último
print(cidades[-2]) # penúltimo

cidades[3] = 'Florianópolis' # modifica o item

print(cidades[3])

# Fatiamento de listas
print(cidades[1:4])
print(cidades[:3])
print(cidades[4:])
print(cidades[::2]) # alternados
print(cidades[::1]) # exibe a lista invertida