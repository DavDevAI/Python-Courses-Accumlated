class Animal: 

    def __init__(self):
        pass

    def hacer_sonido(self): 
        print("hago un pitido")

    def comer(self):
        print('Como muchas veces al día')


    def dormir (self):
        print('Duermo muchas horas')



class Perro (Animal): 
    # pass
    def __init__(self):
        super().__init__()

    def hacer_sonido(self):
        print('Puedo ladrar')

class Gato (Animal): 
     def hacer_sonido(self):
            print('Puedo maullarr')
        

#FUNCION POLIMORFICA SE VA A COMPORTAR SEGUN EL TIPO DE DATO QUE VA A RECIBIR
#FUNCION POLIMORFICA

def hacer_sonido_animal(animal): #va a recibir un tipo de dato genérico, en este caso le paso el tipo de dato animal, el cual es la clase
    #le hago eso porque es generico y va a ser dinamico, mutable
    animal.hacer_sonido()  #como lo descubrí la otra vez me manda el none si llamo dos veces el print()


#main loop
print("Ejemplo de polimorfismo")
print("Clase padre soy un animal")
animal1 = Animal()
#en vez de llamar a la funcion por medio del metodo del objeto, uso la funcion polimorfica y le paso el objeto o instancia recién creada
hacer_sonido_animal(animal1)
#a esto SE LE CONOCE COMO DUCK TYPING, EL TIPO DE OBJETO SE DETERMINA SEGUN SU COMPORTAMIENTO, SEGUN EL TIPO DE DATO QUE LLAMO ES EL METODO 
#QUE VOY A MANDARR A LLAMAR
#EN ESTE CASO SI SE PARECE A UN ANIMAL Y HACE COSAS DE UN ANIMAL ENTONCES VOY A LLAMAR AL ANIMAL, por medio del objeto que le estoy pasando
# va a mandar a llamar a la clase que le pertenece, aqui como le pase objeto del tipo animal(clase padre), llamara los metodos de la clase padre


print ("ejemplo de la clase hija perro")
perro = Perro()
#ahora la llamada será a través de este metodo polimorfico
hacer_sonido_animal(perro)
#aqui si parece perro y se comporta como un perro entonces es un perro, en este caso como le pase un objeto del tipo perro o como es instancia de la clase 
#hija de perro, entonces me va a llamar los metodos relacionados con los de la clase hija perro y se conecta solo a la clase hija porque le estoy pasando
#un objeto de la clase hija

print("ejemplo de la clase hija gato")
gato = Gato ()
hacer_sonido_animal(gato)


