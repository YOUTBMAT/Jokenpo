#imports para randomização e detalhamento
from time import sleep
from random import randint

#Escolha da modalidade, e caso numero inválido pede novamente 
while True: 
    modalidade = int(input('''0.Sair    
1.Humano x humano   
2.Humano x computador   
3.Computador x Computador   
    
Digite a modalidade que deseja jogar: '''))
    if modalidade == 0 or 1 or 2 or     3:
        break   
    else:   
        print('''   
Número/Caractere inválido''')   
        
            
if modalidade == 0: 
    exit()
    
elif modalidade == 1:
    sleep(1)
    jogador1, jogador2 = input("Digite o nome dos jogadores (separado por um espaço): ").split()
    while True: 
      sleep(1)
      jogada1 = int(input(f'''1.Pedra
2.Papel
3.Tesoura 
{jogador1}, digite sua jogada: '''))
                
      print(f"SEM ESPIAR\n"*50)
      sleep(1)
      jogada2 = int(input(f'''1.Pedra
2.Papel
3.Tesoura
{jogador2}, digite sua jogada: '''))
      
      print(f"SEM ESPIAR\n"*50)
      
      #Soletra o jokenpo entre intervalos de 1 sec
      sleep(1)
      print("\nJO")
      sleep(1)
      print("KEN")
      sleep(1)
      print("PO\n")
      sleep(1)

      #De acordo com jogadas define o resultado
      if jogada1 == 1 and jogada2 == 1 or jogada1 == 2 and jogada2 == 2 or jogada1 == 3 and jogada2 == 3:
          print("Empate")
      if jogada1 == 1 and jogada2 == 2 or jogada1 == 2 and jogada2 == 3 or jogada1 == 3 and jogada2 == 1:
          print(f"Parabéns {jogador2}, você venceu")
      if jogada1 == 2 and jogada2 == 1 or jogada1 == 3 and jogada2 == 2 or jogada1 == 1 and jogada2 == 3:
          print(f"Parabéns {jogador1}, você venceu")
      
      #Recomeça a partida, talvez dar a escolha de modalidade novamente, avaliar com os outros
      sleep(1.5)
      jogarNovamente = input("Deseja jogar novamente (s/n)? ")
      if jogarNovamente == "n":
          break
    
elif modalidade == 2:
    sleep(1)
    jogador = input("\nDigite o nome do jogador: ")
    while True:

        sleep(1)
        jogada1 = int(input(f'''\n1.Pedra
2.Papel
3.Tesoura 
{jogador}, digite sua jogada: '''))
        
        #Jogada aleatória do PC
        jogadaPC = randint(1,3)

        #Soletra o jokenpo entre intervalos de 1 sec
        sleep(1)
        print("\nJO")
        sleep(1)
        print("KEN")
        sleep(1)
        print("PO\n")
        sleep(1)
        
        #De acordo com jogadas define o resultado
        if jogada1 == 1 and jogadaPC == 1 or jogada1 == 2 and jogadaPC == 2 or jogada1 == 3 and jogadaPC == 3:
            print("Empate")
        if jogada1 == 1 and jogadaPC == 2 or jogada1 == 2 and jogadaPC == 3 or jogada1 == 3 and jogadaPC == 1:
            print(f"{jogador}, você perdeu")
        if jogada1 == 2 and jogadaPC == 1 or jogada1 == 3 and jogadaPC == 2 or jogada1 == 1 and jogadaPC == 3:
            print(f"Parabéns {jogador}, você venceu")

        #Recomeça a partida, talvez dar a escolha de modalidade novamente, avaliar com os outros
        sleep(1.5)
        jogarNovamente = input("Deseja jogar novamente (s/n)? ")
        if jogarNovamente == "n":
            break

elif modalidade == 3:
    sleep(1)

    #Caso usuario queira dar nomes aos computadores, caso não, come predefinido
    nomes = input("Gostaria de dar nome aos computadores (s/n)? ")
    if nomes == "s":
        sleep(1)
        computador1, computador2 = input("Digite o nome dos computadores (separado por espaço): ").split()
    else:
        computador1 = "Computador 1"
        computador2 = "Computador 2"
    
    while True:
        sleep(1)

        #Jogada aleatória dos PCs
        jogadaPC1 = randint(1,3)
        jogadaPC2 = randint(1,3)

        #Soletra o jokenpo entre intervalos de 1 sec
        sleep(1)
        print("\nJO")
        sleep(1)
        print("KEN")
        sleep(1)
        print("PO\n")
        sleep(1)

        #De acordo com jogadas define o resultado
        if jogadaPC1 == 1 and jogadaPC2 == 1 or jogadaPC1 == 2 and jogadaPC2 == 2 or jogadaPC1 == 3 and jogadaPC2 == 3:
            print("Empate")
        if jogadaPC1 == 1 and jogadaPC2 == 2 or jogadaPC1 == 2 and jogadaPC2 == 3 or jogadaPC1 == 3 and jogadaPC2 == 1:
            print(f"{computador2} venceu")
        if jogadaPC1 == 2 and jogadaPC2 == 1 or jogadaPC1 == 3 and jogadaPC2 == 2 or jogadaPC1 == 1 and jogadaPC2 == 3:
            print(f"{computador1} venceu")

        #Recomeça a partida, talvez dar a escolha de modalidade novamente, avaliar com os outros
        sleep(1.5)
        jogarNovamente = input("Deseja jogar novamente (s/n)? ")
        if jogarNovamente == "n":
            break