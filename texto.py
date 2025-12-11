#Primera opción. Importar todo el módulo
from paquete import gestion_textos

#usar colorear y escribir
gestion_textos.colorear()
gestion_textos.escribir()

#Esto es correcto, pero estamos importando todo el módulo
#para usar la función, tienes que citar el módulo

#Segunda opción. Usar from
from paquete.gestion_textos import colorear,escribir

#usar colorear y escribir
colorear()
escribir()



