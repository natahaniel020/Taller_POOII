from ..models.Sistemas_pedidos import Pedido
from ..storage.json_storage import Pedido
from datetime import datetime

class PedidoParaLlevar(Pedido):
    """
    Pedido para llevar fuera del restaurante.
    Incluye descuento del 10% y tiempo adicional por empaque especial.
    """
    
    def __init__(self, numero_pedido: int, fecha_hora: datetime, items: list, estado: str,
                cliente: str, hora_de_recogida: datetime, empaque_especial: bool):
        super().__init__(numero_pedido, fecha_hora, items, estado, cliente)
        
        # Atributos específicos de pedidos para llevar
        self.hora_de_recogida = hora_de_recogida
        self.empaque_especial = empaque_especial  
    
    def __descuento(self) -> float:
        """Calcula descuento del 10% sobre el subtotal (método privado)"""
        return self.obtener_subtotal() * 0.10
    
    def calcular_total(self) -> float:
        """
        Total = (Subtotal - Descuento 10%) + Impuesto
        """
        subtotal = self.obtener_subtotal()
        impuesto = self.obtener_impuesto()
        descuento = self.__descuento()
        return (subtotal - descuento) + impuesto
    
    def tiempo_estimado_entrega(self) -> int:
        """
        Tiempo = (4 min por item) + 5 min extra si hay empaque especial
        """
        num_items = sum(item["cantidad"] for item in self.obtener_items())
        tiempo_preparacion = num_items * 4
        tiempo_empaque_especial = 5 if self.empaque_especial else 0
        return tiempo_preparacion + tiempo_empaque_especial

    def to_dict(self):
        # Empieza con lo que hace la clase padre
        base = super().to_dict()
        # Agrega los atributos propios y cálculos
        base.update({
            "Hora_": self.hora_de_recogida.isoformat(),
            "Enpaque_Especial": self.empaque_especial,
            "total": self.calcular_total(),
            "tiempo_entrega": self.tiempo_estimado_entrega()
        })
        return base

    @classmethod
    def from_dict(cls, data):
        return cls(
            numero_pedido=data["numero_pedido"],
            fecha_hora=datetime.fromisoformat(data["fecha_hora"]),
            items=data["items"],
            estado=data["estado"],
            cliente=data["cliente"],
            hora_de_recogida=datetime.fromisoformat(data["hora_de_recogida"]),
            empaque_especial=data["empaque_especial"]
        )