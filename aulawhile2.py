palavraChave1 = input("jogador 1, escolha a palavra chave: ")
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
print ("Jogador 2, tente acertar a palavra chave:")
palavraChave = input("Jogador 02 faça sua tentativa: ")
tentativasjogador2 = 0
while palavraChave != palavraChave1:
     print ("Voce errou, tente novamente")
     tentativasjogador2=tentativasjogador2+1
     palavraChave = input("Tente novamente: ")
print (f"Parabéns, você precisou de {str(tentativasjogador2)} tentativas!")
palavraChave2 = input("jogador 2, escolha a palavra chave: ")
print("")
print("")
print("")
print("")
print("")
print("")
print ("Jogador 1, tente acertar a palavra chave:")
palavraChave = input("Jogador 1 faça sua tentativa: ")
tentativasjogador1 = 0
while palavraChave != palavraChave1:
     print ("Voce errou, tente novamente")
     tentativasjogador1=tentativasjogador1+1
     palavraChave = input("Tente novamente: ")
print (f"Parabéns, você precisou de {str(tentativasjogador1)} tentativas!")