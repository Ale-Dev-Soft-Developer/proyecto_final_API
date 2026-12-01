from peewee import (CharField,
                    ForeignKeyField,
                    AutoField,
                    TextField)
from datos.modelos.models import BaseModel
from datos.modelos.user import User

class Post(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    body = TextField()
    user = ForeignKeyField(
        User,backref='posts',
        column_name ='userId',
        on_delete='RESTRICT'
    )
    
class Meta:
    table_name = 'posts'