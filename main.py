from datos.modelos.models import database
from datos.modelos.user import User

database.connect()
print("Conexión OK")
print("Usuarios en la base:", User.select().count())
database.close()