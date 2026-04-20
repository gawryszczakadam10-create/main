from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, wlasciciel, saldo):
        self.wlasciciel = wlasciciel
        self.__saldo = saldo

    def wplac(self, kwota):
        self.__saldo += kwota

    def wyplac(self, kwota):
        if kwota > self.__saldo:
            print("Brak kasy na koncie!")
        else:
            self.__saldo -= kwota

    def pokaz_saldo(self):
        return self.__saldo

    @abstractmethod
    def calculate_monthly_fee(self):
        pass

class SavingsAccount(BankAccount):
    def calculate_monthly_fee(self):
        print(f"{self.wlasciciel} - konto oszczednosciowe, brak oplaty")