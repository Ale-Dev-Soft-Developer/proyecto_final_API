import requests
from prettytable import PrettyTable
from auxiliares.urls import comments_url

def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300

def get_comments(tabla:PrettyTable)