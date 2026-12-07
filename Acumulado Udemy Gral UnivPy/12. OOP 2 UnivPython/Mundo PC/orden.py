from computadora import Computadora
class Orden: 
    contador_ordenes = 0 
    def __init__(self):
            self.id_ordenes = Orden.contador_ordenes
            self.computadoras = []


    def agregar_computadora(self,nombre, monitor, teclado, raton): 
        computadora = Computadora(nombre, monitor, teclado, raton)
        self._computadoras.append(computadora)

    def agregar_computadora_prearmada(self, computadora): 
        self.computadoras.append(computadora)

    def __str__(self):
        return f'''Ordenes actuales: 
                Computadoras = {self.computadoras}
                '''