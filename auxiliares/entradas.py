"""Funciones para solicitar y validar datos ingresados por el usuario."""

from auxiliares.mensajes import (MENSAJE_ID_ENTERO)


def _solicitar_entero(mensaje):
    """Solicita un número entero hasta que el usuario ingrese uno válido."""
    valido = False
    while not valido:
        try:
            numero = int(input(mensaje))
            valido = True
        except ValueError:
            print(MENSAJE_ID_ENTERO)
    return numero


def solicitar_id(recurso, minimo, maximo):
    """Solicita un ID entero dentro del rango [minimo, maximo]."""
    while True:
        numero = _solicitar_entero(f'Ingrese ID de {recurso} [{minimo}-{maximo}]: ')
        if minimo <= numero <= maximo:
            return numero
        print(f'El ID de {recurso} debe estar entre {minimo} y {maximo}.')


def solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede estar vacío.')


def solicitar_si_no(mensaje):
    """Solicita una respuesta s/n y la devuelve como booleano."""
    while True:
        respuesta = input(f'{mensaje} [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Responda "s" para sí o "n" para no.')
