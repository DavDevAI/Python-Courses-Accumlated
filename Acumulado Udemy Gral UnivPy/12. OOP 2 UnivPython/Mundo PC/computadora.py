from perifericos import Monitor, Teclado, Raton, DispositivoEntrada
class Computadora: 
    contador_computadora = 0
    def __init__(self, nombre, monitor, teclado, raton):
        self._id_computadora = Computadora.contador_computadora
        self.nombre = nombre
        self.monitor = []
        self.teclado = []
        self.raton = []
        self.perifericos_desde_orden(monitor, teclado, raton)

        # self.monitor = self.agregar_monitor()
        # self.teclado = self.agregar_teclado()
        # self.raton = self.agregar_raton
    def perifericos_desde_orden(self, tipo, marca, tamanio, tipo_entrada): 
        if tipo == 'monitor': 
            monitor = Monitor(marca, tamanio)
            self.monitor.append(monitor.__str__())
        if tipo == 'teclado': 
            teclado = Teclado(marca, tipo_entrada)
            self.teclado.append(teclado.__str__)
        if tipo == 'raton': 
            raton = Raton(marca, tipo_entrada)
            self.raton.append(raton.__str__)

    def agregar_perifericos(self, tipo, marca, tamanio, tipo_entrada): 
        if tipo == 'monitor': 
            monitor = Monitor(marca, tamanio)
            self.monitor.append(monitor.__str__())
        if tipo == 'teclado': 
            teclado = Teclado(marca, tipo_entrada)
            self.teclado.append(teclado.__str__)
        if tipo == 'raton': 
            raton = Raton(marca, tipo_entrada)
            self.raton.append(raton.__str__)

    def __str__(self):
        return f'''Computadora: 
        Monitor = {self.monitor}
        Teclado = {self.teclado}
        raton = {self.teclado}'''

