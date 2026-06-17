from raspunsuri import raspuns


class ChatBot:
    def __init__(self, nume):
        self.nume = nume

    def raspunde(self, mesaj):
        return raspuns(mesaj)