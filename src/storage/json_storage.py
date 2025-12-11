import json
import os
from ..models.Sistemas_pedidos import Pedido

"""
Clase encargada de guardar y cargar pedidos desde archivos JSON.
Permite que los datos persistan aunque se cierre el programa.
"""

class JSONStorage:
    """Maneja la persistencia de datos en un archivo JSON."""

    def __init__(self, file_path="data/Sistemas_pedidos_mesas.json"):
        # Ruta del archivo donde se guardarán los pedidos
        self.file_path = file_path
        # Asegura que la carpeta 'data' exista
        self._ensure_data_directory()


    def _ensure_data_directory(self):
        """Crea el directorio donde va el JSON si no existe."""
        # Obtiene la carpeta donde debe estar el archivo
        data_dir = os.path.dirname(self.file_path)
        # Si la carpeta no existe, la crea
        if data_dir and not os.path.exists(data_dir):
            os.makedirs(data_dir)
            print(f"📂 Directorio {data_dir} creado")


    def load_Pedido(self):
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            # Convertir diccionarios en objetos (polimórfico)
            pedidos = []
            for p in data:
                clase = p.get("clase")
                if clase == "PedidoSalon":
                    from src.services.PedidoSalon_Services import PedidoSalon
                    pedidos.append(PedidoSalon.from_dict(p))
                # Aquí podrías agregar más tipos de pedido
            return pedidos
        except json.JSONDecodeError:
            backup_file = f"{self.file_path}.backup"
            os.rename(self.file_path, backup_file)
            return []


    def save_pedidos(self, pedidos):
        """Guarda la lista de pedidos en un archivo JSON."""

        try:
            # Asegura que la carpeta existe
            self._ensure_data_directory()

            # Convierte objetos Pedido → diccionarios
            data = [pedido.to_dict() for pedido in pedidos]

            # Abre archivo en modo escritura y guarda JSON formateado
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)

            print(f"💾 {len(pedidos)} pedidos guardados en {self.file_path}")
            return True

        except Exception as e:
            print(f"❌ Error al guardar pedidos: {e}")
            return False


    def file_exists(self):
        """Verifica si el archivo JSON existe."""
        return os.path.exists(self.file_path)


    def get_file_info(self):
        """Retorna información básica del archivo JSON."""

        # Si no existe, indica que no existe
        if not self.file_exists():
            return {"exists": False}

        try:
            # Obtiene información del archivo
            stat = os.stat(self.file_path)

            return {
                "exists": True,
                "size": stat.st_size,     # Tamaño en bytes
                "modified": stat.st_mtime, # Fecha de modificación
                "path": self.file_path
            }

        except Exception as e:
            # Error inesperado al leer el archivo
            return {"exists": True, "error": str(e)}
