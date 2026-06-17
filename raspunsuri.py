def raspuns(text):
    text = text.lower()

    if "salut" in text:
        return "Salut! Ce faci?"

    elif "python" in text:
        return "Python este limbajul meu preferat."

    elif "la revedere" in text:
        return "O zi buna!"

    elif "nume" in text:
        return "Eu sunt PyBot."

    elif "ce faci" in text:
        return "Invat Python impreuna cu tine."

    elif "adio" in text:
        return "O zi buna!"

    else:
        return "Nu am inteles intrebarea."
