from peewee import (AutoField,
                    DecimalField)
from datos.modelos.models import BaseModel

class Geo(BaseModel):
    id = AutoField()
    lat = DecimalField(max_digits=8,decimal_places=6)
    lng = DecimalField(max_digits=9,decimal_places=6)
    
    class Meta:
        table_name = 'geo'