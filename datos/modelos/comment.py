from peewee import (CharField,
                    ForeignKeyField,
                    AutoField,
                    TextField)
from datos.modelos.models import BaseModel
from datos.modelos.post import Post

class Comment(BaseModel):
    id = AutoField()
    name = CharField(max_length=255)
    email = CharField(max_length=100)
    body = TextField()
    
    post = ForeignKeyField(
        Post,backref='comments',
        column_name='postId',
        on_delete='RESTRICT'
    )
    
    class Meta:
        table_name = 'comments'