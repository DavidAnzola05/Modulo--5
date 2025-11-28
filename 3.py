class CuentaBancoDAAC:
    def __init__(self, titular):
        self.titular = titular
        self.__saldo = 0

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad

    def ver_saldo(self):
        return self.__saldo


cuentaDAAC = CuentaBancoDAAC("David")
cuentaDAAC.depositar(1000)
print(cuentaDAAC.ver_saldo())
class CuentaBancoDAAC:
    def __init__(self, titular):
        self.titular = titular
        self.__saldo = 0

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad

    def ver_saldo(self):
        return self.__saldo