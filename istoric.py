class Istoric:
    def __init__(self):
        self.mesaje = []

    def adauga_mesaj(self, mesaj):
        self.mesaje.append(mesaj)

    def afiseaza(self):
        for mesaj in self.mesaje:
            print(mesaj)