import requests
from prettytable import PrettyTable
from auxiliares.urls import users_url
from auxiliares.respuestas import (respuesta_exitosa,mostrar_resultado)
from auxiliares.mensajes import (api_no_devolvio_usuarios,
                                 no_se_obtuvieron_usuarios,
                                 api_no_devuelve_usuario,
                                 api_no_pudo_obtener_usuario,
                                 usuario_creado,
                                 no_se_pudo_crear_usuario,
                                 info_usuario,
                                 usuario_actualizado,
                                 no_se_pudo_actualizar_usuario,
                                 usuario_eliminado,
                                 no_se_pudo_eliminar_usuario)


