from cachorro import Cachorro
from gato import Gato

def main():
    cachorro = Cachorro("Rex", 5)
    gato = Gato("Mimi", 3)

    print(" Cachorro:")
    print(cachorro.exibirDados())
    print("Som:", cachorro.emitirSom())

    print("\n Gato:")
    print(gato.exibirDados())
    print("Som:", gato.emitirSom())

if __name__ == "__main__":
    main()