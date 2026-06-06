class Cajero:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

    def consultar_saldo(self):
        return print(f"Saldo disponible: {self.saldo:,.0f} pesos")
    
    def depositar(self):
        monto = float(input("Ingrese el monto a depositar: "))

        if monto>0:
            self.saldo+=monto
            print(f"Deposito realizado correctamente. su nuevo saldo es ${self.saldo:,.0f}")
        else:
            print("Monto invalido")

    def retirar(self):

        monto=float(input("Ingrese el monto a retirar"))
        if (monto<0):
            print("Monto invalido")
        
        elif monto>self.saldo:
            print("Saldo insuficiente")
        
        else:
            self.saldo-=monto
            print(f"El retiro de ${monto:,.0f}, se ha realizado correctamente")
    
    def menu(self):
        while True:
            print("\n ====== CAJERO AUTOMATICO ======\n1. Consultar saldo\n2.Depositar\n3.Retirar\n4.Salir")

            opcion = input("Indique el numero de su opcion: ")

            if opcion == "1":
                self.consultar_saldo()
            elif opcion == "2":
                self.depositar()
            elif opcion == "3":
                self.retirar()
            elif opcion == "4":
                print("Gracias por usar el cajero")
                break
            else:
                print("Opcion invalida")

cliente = Cajero("David", 5000000)

cliente.menu()