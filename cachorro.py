from animal import Animal

class Cachorro(Animal):
    def __init__(self, nome: str, idade: int):
        super().__init__(nome, idade)

    def emitirSom(self) -> str:
        return "Au au!"