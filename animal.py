from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome: str, idade: int):
        self._nome = nome
        self.__idade = idade

    @abstractmethod
    def emitirSom(self) -> str:
        pass

    @property
    def idade(self) -> int:
        return self.__idade

    @idade.setter
    def idade(self, nova_idade: int):
        if nova_idade >= 0:
            self.__idade = nova_idade
        else:
            raise ValueError("Idade não pode ser negativa.")

    def exibirDados(self) -> str:
        return f"Nome: {self._nome}, Idade: {self.__idade}"
