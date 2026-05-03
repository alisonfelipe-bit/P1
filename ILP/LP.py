import math

def questao1():
    print("//---------------------//")
    print("Calculadora Simples:")
    print("//---------------------//")

    a = int(input("Digite o primeiro numero:"))
    b = int(input("Digite o primeiro numero:"))
    print("----------------------------------------------------")

    print("Soma:", a + b)
    print("Subtração:", a - b)
    print("Multiplicação:", a * b)
    print("Divisão:", a / b)

    print("----------------------------------------------------")


def questao2():
     print("//---------------------//")
     print("Conversor de Temperatura:")
     print("//---------------------//")

     c = int(input("Digite a temperatura em graus Celsius "))
     F = (c*1.8)+32

     print("----------------------------------------------------")
     print(" Fahrenheit é:",F)
     print("----------------------------------------------------")


def questao3():
     print("//---------------------//")
     print("Área do Círculo:")
     print("//---------------------//")

     r = int(input("Raio"))
     import math
     areaC = math.pi*(r**2)

     print("Área",areaC)

def questao4():
     print("//---------------------//")
     print("Área do Triângulo:")
     print("//---------------------//")
    
     b = int(input("Digite a base:"))
     a = int(input("Digite a altura:"))

     area = (b*a)/2
     print(area)

def questao5():
     print("//---------------------//")
     print("Volume da Esfera:")
     print("//---------------------//")

     r = int(input("raio"))
     import math
     volume = (4/3)*math.pi*r**3
     print(volume)


def questao6():
     print("//---------------------//")
     print("Calculadora de Média Aritmética:")
     print("//---------------------//")

     n1 = float(input("Digite a primeira nota:"))
     n2 = float(input("Digite a segunda nota:"))
     n3 = float(input("Digite a terceira nota:"))

     media = (n1 + n2 + n3) / 3

     print("Notas:", n1, n2, n3)
     print("Média:", media)

def questao7():
     print("//---------------------//")
     print("uhfuhfuhu")
     print("//---------------------//")
     
     for i in range(1 , 5):
       nota = int(input(f"Digite a nota {i}:"))
       pesoa = int(input(f"Digite o peso da nota {i}:"))
       
       soma += nota * pesoa
       soma_pesoa += pesoa

       media = soma/soma_pesoa
       print(media)

def main(): 
     print("Lkwokdko1")
     questao1()
     questao2()
     questao3()
     questao4()
     questao5()
     questao6()
main()