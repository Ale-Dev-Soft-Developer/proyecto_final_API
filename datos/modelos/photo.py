from peewee import (CharField,
                    ForeignKeyField,
                    AutoField)
from datos.modelos.models import BaseModel
from datos.modelos.album import Album

class Photo(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    url = CharField(max_length=2083)
    thumbnailUrl = CharField(max_length=2083)
    
    album = ForeignKeyField(
        Album,backref='photos',
        column_name='albumId',
        on_delete='RESTRICT'
    )
    
    class Meta:
        table_name = 'photos'