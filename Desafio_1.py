import time

totalp = 0
totalf = 0


inicio = int == 0

tempo = int(input("Quantas vezes deseja viajar ao passado?: "))
for i in range(inicio, tempo):
    escolhaano = int(input("Para qual ano deseja viajar?: "))
    if escolhaano > 2025:
      totalf = totalf + 1
      print ("Você viajou para o futuro!")
    elif escolhaano < 2025:
        totalp = totalp + 1
        print ("Você viajou para o passado!")
    
    time.sleep(1) # aguarda 1 segundo entre cada numero

print ("--------------------------------------------")
print ("Você viajou", totalp, "vezes para o Passado")
print ("Você viajou", totalf, "vezes para o futuro")
print ("--------------------------------------------")






