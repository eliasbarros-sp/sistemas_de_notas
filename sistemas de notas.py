'''declare as variaveis, exemplo: nota1'''
'''apos dizer qual é o tipo dela'''
''' float: numero quebrado'''
'''input ele recebe os valores digitados pelo usuario'''

#entrada
nota1 = float(input("digite sua nota 1:"))

nota2 = float(input("digite sua nota 2:"))

nota3 = float(input("digite sua nota 3:"))

#processamento

media = (nota1 + nota2 + nota3) / 3

#saida
#recebimento das respostas do usuario

print(f'nota1: {nota1} \n nota2 {nota2} \n nota3 {nota3} \n media {media:.2f}')
                                                                       #trouxe apenas 2 casas apos a virgula

#input = entrada 
#print = saida 

if (media >= 6): 
  print('aprovado')

else:
  print('reprovado')