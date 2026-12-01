from peewee import (CharField,
                    ForeignKeyField,
                    AutoField)
from datos.modelos.models import BaseModel
from datos.modelos.geo import Geo

class Address(BaseModel):
    id = AutoField()
    street = CharField(max_length=100)
    suite = CharField(max_length=50)
    city = CharField(max_length=50)
    zipcode = CharField(max_length=20)
    
    geo = ForeignKeyField(
        Geo,backref='address',
        column_name='geoId',
        unique=True,
        on_delete='RESTRICT'
    )
    
    class Meta:
        table_name = 'address'