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
    jogador1, jogador2 = input("Digite o nome dos jogadores (separado por um espaço): ").split()
    while True: 
      
      jogada1 = int(input(f'''1.Pedra
2.Papel
3.Tesoura 
{jogador1}, digite sua jogada: '''))
                
      print(f"SEM ESPIAR\n"*50)

      jogada2 = int(input(f'''1.Pedra
2.Papel
3.Tesoura
{jogador2}, digite sua jogada: '''))
      
      print(f"SEM ESPIAR\n"*50)
      
    #Soletra o jokenpo entre intervalos de 1 sec
      print("JO")
      sleep(1)
      print("KEN")
      sleep(1)
      print("PO")
      sleep(1)

    #De acordo com jogadas define o resultado
      if jogada1 == 1 and jogada2 == 1 or jogada1 == 2 and jogada2 == 2 or jogada1 == 3 and jogada2 == 3:
          print("Empate")
      if jogada1 == 1 and jogada2 == 2 or jogada1 == 2 and jogada2 == 3 or jogada1 == 3 and jogada2 == 1:
          print(f"Parabéns {jogador2}, você venceu")
      if jogada1 == 2 and jogada2 == 1 or jogada1 == 3 and jogada2 == 2 or jogada1 == 1 and jogada2 == 3:
          print(f"Parabéns {jogador1}, você venceu")
    
      jogarNovamente = input("Deseja jogar novamente (s/n)? ")
      if jogarNovamente == "n":
          break
    