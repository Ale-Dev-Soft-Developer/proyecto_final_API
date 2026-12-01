from peewee import (CharField,
                    BooleanField,
                    ForeignKeyField,
                    AutoField)
from datos.modelos.models import BaseModel
from datos.modelos.user import User

class Todo(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    completed = BooleanField(default=False)
   
    user = ForeignKeyField(
        User,backref='todos',
        column_name='userId',
        on_delete='RESTRICT'
    )
    
    class Meta:
        table_name = 'todos'