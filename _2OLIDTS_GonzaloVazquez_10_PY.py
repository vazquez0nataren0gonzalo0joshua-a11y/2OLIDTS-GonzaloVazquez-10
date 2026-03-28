class Nodo:
    def __init__(self, valor):
        self.dato = valor
        self.siguiente = None

def agregar_nodo(cabeza, valor):
    nuevo_nodo = Nodo(valor) 
    actual = cabeza
    if cabeza is None:
        cabeza = nuevo_nodo
    else:
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo_nodo
    return cabeza 

def imprimir_lista(cabeza):
    actual = cabeza
    while actual is not None:
        print(actual.dato, " ")
        actual = actual.siguiente
    print()

def borrar_lista(cabeza):
    while cabeza is not None:
        siguiente = cabeza.siguiente
        cabeza = siguiente
        print("Elemento borrado ")
    print()

def main():
    cabeza = None 
    tamano_lista = int(input("Ingrese la cantidad de elementos que desea agregar a la lista:"))
    
    if tamano_lista <= 0:
        print("Cantidad de elementos no valida")
        return 1
        
    for i in range(tamano_lista):
        var = str(i+1)
        valor = int(input("Ingrese dato "+var+" :"))
        cabeza = agregar_nodo(cabeza, valor)
        
    print("Imprimiendo Lista de numeros")
    imprimir_lista(cabeza)
    borrar_lista(cabeza)
    return 0

if __name__ == "__main__":
    main()