from peewee import (CharField,
                    ForeignKeyField,
                    AutoField,
                    TextField)
from datos.modelos.models import BaseModel
from datos.modelos.user import User

class Album(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    
    user = ForeignKeyField(
        User,backref='albums',
        column_name='userId',
        on_delete='RESTRICT'
    )
    
    class Meta:
        table_name = 'albums'