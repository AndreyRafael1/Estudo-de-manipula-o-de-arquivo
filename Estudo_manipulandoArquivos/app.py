#MODE
# r = leitura 
# a = append / incrementar
# w = escrita (Exclui as demais informações)
# x = criar arquivo
# r+ = leitura + escrita


#arquivo = open('Estudo_manipulandoArquivos/teste2.txt','x')
#print(arquivo.readable())  #mostra se o arquivo pode ser lido ou nao
#print(arquivo.read())      #printa todo o conteudo do arquivo
#print(arquivo.readline())  #vai ler a primeira linha do arquivo

# lista = arquivo.readlines()   #pega todos os arquivos e transforma em uma lista manipulavel
# print (lista)
# print(lista[3])               #da pra usar o index tambem


#arquivo.write('SQL\n')          #adicionando 

#arquivo.close()

import os
if os.path.exists('Estudo_manipulandoArquivos/teste2.txt'):  #serve pra validar a existencia do arquivo
    os.remove('Estudo_manipulandoArquivos/teste2.txt')       #serve para remover o arquivo
else:
    print('Esse diretorio não existe')