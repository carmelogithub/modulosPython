# Utilizas el paquete date
# muestra la hora actual
# muestra el mes actual
# dime qué día será dentro de 13 días
# cuántos días faltan para fin de año
#
# *trabajar con paquete date y los módulos
# date, time, datetime, timedelta...

#En Python hay un paquete llamado datetime que contiene módulos y clases relacionados con fecha/hora


from datetime import date, datetime, timedelta

hoy=date.today()
print("hoy es ", hoy)
dia=hoy.day
print("dia es ", dia)

# dime qué día será dentro de 13 días
#la variable hoy tiene el día actual
futuro=hoy+timedelta(days=13)
print("dentro de 13 días es ",futuro)

#mostrar la hora actual
from datetime import time
hora=time(14,30,15)
print("la hora que hemos puesto son las ", hora.hour)
ahora=datetime.now()
print("la hora actual es ", ahora.hour)

print("el mes actual es ",hoy.month)

fin=datetime(2025,12,31,23,59,59)

resto=fin-ahora
print("hasta fin de año faltan ",resto)