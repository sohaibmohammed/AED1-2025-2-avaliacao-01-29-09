class Dono:
    def __init__(self, id_dono: int, nome_dono: str, endereco_dono: str):
        self.id = id_dono
        self.nome = nome_dono
        self.endereco = endereco_dono

    def __str__(self):
        return f"Dono: {self.nome}"