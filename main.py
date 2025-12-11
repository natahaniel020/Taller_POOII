import sys
import os

# Agregar las rutas necesarias al path
directorio_actual = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, directorio_actual)
sys.path.insert(0, os.path.join(directorio_actual, 'ui'))
sys.path.insert(0, os.path.join(directorio_actual, 'src'))

# Importar el menú principal
try:
    from menu import MenuPrincipal
except ImportError:
    from ui.menu import MenuPrincipal


def main():
    """
    Función principal del programa
    Crea el menú y lo ejecuta
    """
    try:
        # Limpiar pantalla
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Mostrar mensaje de bienvenida
        print("=" * 60)
        print("  SISTEMA DE GESTIÓN DE PEDIDOS")
        print("=" * 60)
        print("Cargando sistema...")
        
        # Crear instancia del menú y ejecutar
        menu = MenuPrincipal()
        menu.mostrar_menu_principal()
        
    except KeyboardInterrupt:
        # Si el usuario presiona Ctrl+C
        print("\n\n  Programa interrumpido")
        print(" ¡Hasta luego!")
        
    except ImportError as e:
        # Si falta algún archivo
        print(f"\n Error: No se pudo importar un módulo")
        input("\nPresiona Enter para salir...")
        
    except Exception as e:
        # Cualquier otro error
        print(f"\n Error inesperado: {e}")
        input("\nPresiona Enter para salir...")


if __name__ == "__main__":
    """
    Este código se ejecuta solo cuando corres este archivo directamente
    No se ejecuta si importas este archivo desde otro lado
    """
    main()