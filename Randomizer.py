import random

num_aleatorio = random.randint(1, 100)

#print(num_aleatorio)                                       # Apenas para teste, remova ou comente esta linha no código final
print("""
==========================================================      
Jogo da Adivinhação! 
Tente adivinhar o número que estou pensando entre 1 e 100.
==========================================================      
 """)
while True:                                                 # Loop infinito até o usuário acertar
    chute = int(input("Digite um número entre 1 e 100: "))  # Solicita o chute do usuário
    if chute == num_aleatorio:                              # Verifica se o chute está correto
        print("Parabéns! Você acertou o número.")
        break                                               # Sai do loop se o usuário acertar                 
    elif chute >= num_aleatorio:                            # Verifica se o chute é maior que o número aleatório
        print("Muito alto! Tente novamente.")       
    else:                                                   # Caso contrário, o chute é menor que o número aleatório
        print("Muito baixo! Tente novamente.")

