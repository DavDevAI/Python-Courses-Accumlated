class DispositivoEntrada: 
    def __init__(self, marca, tipo_entrada):
        self.marca = marca
        self.tipo_entrada = tipo_entrada

class Raton(DispositivoEntrada): 
    contador_ratones = 0 
    def __init__(self, marca, tipo_entrada):
        super().__init__(marca, tipo_entrada)
        self.id_raton = Raton.contador_ratones

    def __str__(self):
        return f'''Raton: 
                        Marca = {self.marca}
                        Tipo de Entrada = {self.tipo_entrada}
                '''

class Teclado(DispositivoEntrada): 
    contador_teclados = 0 
    def __init__(self, marca, tipo_entrada):
        super().__init__(marca, tipo_entrada)
        self.id_raton = Raton.contador_ratones

    def __str__(self):
        return f'''Teclado: 
                        Marca = {self.marca}
                        Tipo de Entrada = {self.tipo_entrada}
                '''
class Monitor: 
    contador_monitores = 0 
    def __init__(self, marca, tamanio):
          self.id_monitor = Monitor.contador_monitores
          self.marca = marca
          self.tamanio = tamanio
    
    def __str__(self): 
        return f'''Monitor: 
                Marca = {self.marca}
                Tamaño = {self.tamanio}
        '''

