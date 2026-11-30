from peewee import Model, AutoField,CharField,ForeignKeyField
from datos.modelos.address import Address
from datos.modelos.models import BaseModel

        
class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=50,null=False)
    username = CharField(max_length=25,null=False)
    email = CharField(max_length=255,null=False)
    address = ForeignKeyField(
        Address,backref='users',
        column_name='addressId',
        on_delete='RESTRICT'
        )
    phone = pass
    