from chatbot import ChatBot
from utilizator import Utilizator
from istoric import Istoric


utilizator = Utilizator("Adi")
bot = ChatBot("PyBot")
istoric = Istoric()

print("Scrie 'exit' pentru inchidere.")

while True:
    mesaj = input("Tu: ")

    if mesaj.lower() == "exit":
        break

    raspuns_bot = bot.raspunde(mesaj)

    istoric.adauga_mesaj("Tu: " + mesaj)
    istoric.adauga_mesaj("Bot: " + raspuns_bot)

    print("Bot:", raspuns_bot)

print("\n--- Istoric Conversatie ---")
istoric.afiseaza()