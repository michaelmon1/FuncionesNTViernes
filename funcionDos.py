

#crear una lista de 20 notas
import random
def crear_lista_notas(candidadNotas):
    notas=[]

    for _ in range(candidadNotas):
        nota=random.randint(1,5)
        notas.append(nota)
    return notas

