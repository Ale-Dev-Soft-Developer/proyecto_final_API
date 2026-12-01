from peewee import (CharField,
                    AutoField)
from datos.modelos.models import BaseModel

class Company(BaseModel):
    id = AutoField()
    name = CharField(max_length=255)
    catchPhrase = CharField(max_length=255)
    bs = CharField(max_length=255)
    
    class Meta:
        table_name = 'company'