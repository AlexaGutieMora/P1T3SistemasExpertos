# Modus Ponens: Si P → Q y P, entonces Q

def modus_ponens(P, implica):
    # implica es (P, Q)
    if implica[0] == P and P is True:
        return implica[1]  # Devuelve Q
    return None

# Regla: Si llueve (P), entonces la calle está mojada (Q)
llueve = True
implicacion = (True, "La calle está mojada")

conclusion = modus_ponens(llueve, implicacion)
print("🔎 Modus Ponens →", conclusion)
