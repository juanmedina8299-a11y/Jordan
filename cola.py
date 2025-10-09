# --- Implementación de una Cola sin objetos ---

# Cola vacía
cola = []

# --- Funciones básicas ---
def esta_vacia(cola):
    return len(cola) == 0  #Lo que hace esta funcion es darle el valor a la cola

def encolar(cola, elemento):  # Enqueue
    cola.append(elemento)
    print(f"Se encoló: {elemento}") #Aqui lo que se realiza es ir poniendo elementos (como platos)

def desencolar(cola):  # Dequeue
    if not esta_vacia(cola):
        elemento = cola.pop(0)   #Esta funcion lo que hace es quitar un elemento con el "pop", siempre y cuando haya elementos
        print(f"Se desencoló: {elemento}")
        return elemento
    else:
        print("La cola está vacía. No se puede desencolar.")      #si no hay elementos, pone este mensaje

def ver_frente(cola):  # Front
    if not esta_vacia(cola):
        print(f"Elemento al frente: {cola[0]}")
        return cola[0]                            #Esta funcion hace el llamar el valor inicial de la cola o fila (El primer valor agregado a la cola)
    else:
        print("La cola está vacía.")
                                                   #Si no hay elementos, se pone este mensaje
def mostrar_cola(cola):
    print("Estado actual de la cola:", cola)          #En esta funcion, muestra el orden y elementos de la cola o fila


# --- Uso paso a paso ---
print("¿La cola está vacía?", esta_vacia(cola))

encolar(cola, elemento=input("persona:"))
encolar(cola, elemento=input("persona2:"))
encolar(cola, elemento=input("persona3:"))

mostrar_cola(cola)
ver_frente(cola)

desencolar(cola)
mostrar_cola(cola)

desencolar(cola)
desencolar(cola)
desencolar(cola)  # Intento extra

print("¿La cola está vacía?", esta_vacia(cola))
