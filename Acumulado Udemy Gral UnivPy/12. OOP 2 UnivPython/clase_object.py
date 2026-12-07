'''
Cuando estamos trabajando con clases, si no especificamos de que clase estamos heredando, estamos herando dela clase object que es 
LA CLASE MASTER, LA CLASE MASTER DE TODAS LAS CLASES EN all of LENGUAGE PYTHON
__init__()
__str__()
__eq__()
metodos magicos dunder de la clase object
por ejemplo en unsa clase nueva, a la cual le hago su __init__ realmente estoy sobreescribiendo de la clase padre de todos OBJECT
por lo que cuando creo un nuevo init estoy sobreescribiendo con los atributos que quiero para esa clase en específico, sobrescribiendo el init de la object
que es el papa de todos
'''
#no tenemos que especificar que heredamos dela clase obhject explicitamente

class Persona: 
    def __init__(self, nombre, apellido): 
        self.nombre = nombre
        self.apellido = apellido

    #sobreescribir el metodo __str__
    def __str__(self): #como es de la del papa de todos, es como la de init y cada que se construye y se llama el objeto viene con el de defecto
        # PERO SOLO AUTOMATICAMENTE POR DEFECTO DESDE EL METODO PRINT
        return f'''Persona: 
        nombre = {self.nombre}
        apellido = {self.apellido}
        Dir. memoria {super.__str__(self)}'''#usamos la palabra super para pasar lo dela herencia (vistio antes) # asi accedo al metodo definido en la clase padre
    


persona1 = Persona('Ana', 'Martínez')
print(persona1) #el metodo __str__() se llama automáticamente desde el print
# print(persona1.__str__()) esto es opcional

#si no se hubiera sobre escrito ese metodo, solo se imprimiría el oobjecto como tal, su direccion de memoria, (como ha pasado en otros casos)
#la direccion de memoria donde se creo este objeto
