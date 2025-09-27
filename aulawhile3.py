nome_jogador1 = input("Usuário 1:  ")
nome_jogador2 = input("Usuário 2:  ")

palavraChave1 = input(f"{nome_jogador1}, escolha a palavra chave: ")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print (f"{nome_jogador2}, tente acertar a palavra chave: ")
palavraChave = input(f"{nome_jogador2} faça sua tentativa: ")
tentativasjogador2 = 0
while palavraChave != palavraChave1:
     print ("Você errou, tente novamente")
     tentativasjogador2=tentativasjogador2+1
     palavraChave = input("Você errou, Tente novamente: ")
print (f"Parabéns {nome_jogador2}, você precisou de {str(tentativasjogador2)} tentativas!")
palavraChave2 = input(f"{nome_jogador2}, escolha a palavra chave: ")
print("")
print("")
print("")
print("")
print("")
print("")
print (f"{nome_jogador1}, tente acertar a palavra chave:")
palavraChave = input(f"{nome_jogador1}, faça sua tentativa: ")
tentativasjogador1 = 0
while palavraChave != palavraChave2:
     print ("Você errou, tente novamente")
     tentativasjogador1=tentativasjogador1+1
     palavraChave = input("Tente novamente: ")
print (f"Parabéns, você precisou de {str(tentativasjogador1)} tentativas!")
if tentativasjogador1<tentativasjogador2:
   print (f"{str(nome_jogador1)} acertou com menos tentativas que {str(nome_jogador2)}, dito isso, {str(nome_jogador1)} venceu!")
elif tentativasjogador2<tentativasjogador1:
    print (f"({str(nome_jogador2)} acertou com menos tentativas que {str(nome_jogador1)},dito isso, {str(nome_jogador2)} venceu!")