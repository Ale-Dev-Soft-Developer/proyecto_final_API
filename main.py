"""Punto de entrada de la aplicación cliente de JSONPlaceholder."""

from presentacion.presentacion_menu import menu_principal


if __name__ == '__main__':
    try:
        menu_principal()
    except KeyboardInterrupt:
        print('\nPrograma finalizado por el usuario.')
