from peewee import (AutoField,CharField,ForeignKeyField,IntegerField)
from datos.modelos.address import Address
from datos.modelos.company import Company
from datos.modelos.models import BaseModel

        
class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=50)
    username = CharField(max_length=25, unique=True)
    email = CharField(max_length=255, unique=True)
    phone = CharField(max_length=30)
    website = CharField(max_length=255, null=True)
    address = ForeignKeyField(
        Address, backref='user',
        column_name='addressId',
        unique=True,
        on_delete='RESTRICT'
    )
    company = ForeignKeyField(
        Company, backref='user',
        column_name='companyId',
        unique=True,
        on_delete='RESTRICT'
    )

    class Meta:
        table_name = 'users'