# Modus Tollens: Si P → Q y ¬Q, entonces ¬P
def modus_tollens(implica, Q):
    # implica es (P, Q)
    if implica[1] == True and Q is False:  
        return False  # Negación de P
    return None

# Regla: Si llueve (P), entonces la calle está mojada (Q)
implicacion = ("Llueve", True)  # P → Q
calle_mojada = False  # ¬Q

resultado = modus_tollens(("Llueve", calle_mojada), calle_mojada)
if resultado is False:
    print("🔎 Modus Tollens → No está lloviendo")
else:
    print("No se puede concluir")
