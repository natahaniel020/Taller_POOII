from abc import ABC, abstractmethod
from datetime import datetime


class Pedido(ABC):
    """
    Clase abstracta base para todos los tipos de pedidos.
    
    ENCAPSULAMIENTO:
    - Atributos privados (__): numero_pedido, fecha_hora, items, estado
    - Atributo protegido (_): cliente, estado_cocina
    """
    
    def __init__(self, numero_pedido: int, fecha_hora: datetime, items: list, estado: str, cliente: str):
        # Atributos privados - solo accesibles dentro de la clase
        self.__numero_pedido = numero_pedido
        self.__fecha_hora = fecha_hora
        self.__estado = estado
        self.__items = items if items else []  # Inicializar como lista vacía si es None
        
        # Atributos protegidos - accesibles en clases hijas
        self._cliente = cliente
        self._estado_cocina = "pendiente"
    
    # MÉTODOS ABSTRACTOS - Deben ser implementados por todas las clases hijas
    @abstractmethod
    def calcular_total(self) -> float:
        """Calcula el total del pedido según el tipo (POLIMORFISMO)"""
        pass
    
    @abstractmethod
    def tiempo_estimado_entrega(self) -> int:
        """Calcula tiempo estimado en minutos según el tipo (POLIMORFISMO)"""
        pass

    #-------------------------------------------------------------------------------
    # MÉTODOS PRIVADOS - Cálculos internos encapsulados
    def __subtotal(self) -> float:
        """Calcula el subtotal sumando precio * cantidad de todos los items"""
        return sum(item["precio"] * item["cantidad"] for item in self.__items)
    
    def __impuesto(self) -> float:
        """Calcula el impuesto (5.51% sobre el subtotal)"""
        return self.__subtotal() * 0.0551
    #---------------------------------------------------------------------------------
    
    # -------------------------
    # Métodos públicos
    # -------------------------
    def obtener_subtotal(self):
        return self.__subtotal()

    def obtener_impuesto(self):
        return self.__impuesto()

    def obtener_items(self):
        """Método para acceder a los items de forma controlada"""
        return self.__items

    def agregar_item(self, items: list) -> None:
        self.__items.extend(items)
    
    def actualizar_estado_cocina(self, num: int) -> str:
        """
        Actualiza el estado del pedido en cocina.
        Args:num: índice del estado (0: pendiente, 1: en preparación, 2: listo, 3: entregado, 4: cancelado)
        Returns:
            Estado actualizado
        """
        fases = ["pendiente", "en preparación", "listo", "entregado", "cancelado"]
        if 0 <= num < len(fases):
            self._estado_cocina = fases[num]
        else:
            self._estado_cocina = "Estado inválido"
        return self._estado_cocina
    
    
    #Comvierte los atributos a dicionario
    def to_dict(self):
        return {
            "clase": self.__class__.__name__,
            "numero_pedido": self.__numero_pedido,
            "fecha_hora": self.__fecha_hora.isoformat(),
            "items": self.__items,
            "estado": self.__estado,
            "cliente": self._cliente,
            "estado_cocina": self._estado_cocina
    }
    #Convierte un diccionario en un objeto.
@classmethod
@abstractmethod
def from_dict(cls, data):
        pass
