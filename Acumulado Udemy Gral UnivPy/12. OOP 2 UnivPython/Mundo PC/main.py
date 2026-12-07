from computadora import Computadora
from perifericos import Monitor, Teclado, Raton, DispositivoEntrada
from orden import Orden

#polimorfica para mis objetos
def imprimir_contenido(objeto): 
    print(objeto) # aqui no es tan explicito porque es la polimorfica y aparte traigo la dunder de __str__ que automaticamente 
    #se construye cuando se mete dentro del metodo de print


raton1 = Raton('logitech', 'usb_c')
teclado1 = Teclado('corsair', 'usb_c')
monitor1 = Monitor('ghia', '27 pulgs')

computadora1 = Computadora('PC_Gamer_Escritorio')
computadora1.agregar_perifericos(tipo='monitor', marca = 'ghia', tamanio='27pugs', tipo_entrada='hdmi' )
computadora1.agregar_perifericos(tipo='raton', marca='logitech', tipo_entrada='usb', tamanio='normal')
computadora1.agregar_perifericos(tipo='teclado', marca='corsair', tipo_entrada='usb', tamanio='normal')
imprimir_contenido(computadora1)

orden1 = Orden()
orden1.agregar_computadora_prearmada(computadora1)
print('Imprimiendo computadora primero habiendo creado computadora')
imprimir_contenido(orden1)

# raton1 = Raton(tipo = 'raton', marca='logitech', tipo_entrada='usb_c', tamanio = 'normal')
# teclado1 = Teclado(tipo='teclado',marca = 'corsair', tipo_entrada='usb_c', tamanio = 'normal')
# monitor1 = Monitor(tipo='monitor', marca = 'ghia', tamanio = '27 pulgs', tipo_entrada = 'hdmi')

# orden2 = Orden()
# orden2.agregar_computadora(monitor = monitor1, teclado=teclado1, raton=raton1)
# print('Imprimiendo computadora ensamblada desde la orden')
# imprimir_contenido(orden2)


