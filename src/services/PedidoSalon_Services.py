from ..models.Sistemas_pedidos import Pedido
from ..storage.json_storage import JSONStorage
from datetime import datetime

class PedidoSalon(Pedido):
    """
    Pedido para consumo en el salón del restaurante.
    Incluye propina sugerida del 10% sobre el subtotal.
    """
    def __init__(self, numero_pedido: int, fecha_hora: datetime, items: list, estado: str, 
                 cliente: str, numero_mesa: int, num_comensales: int, mesero_asignado: str, storage=None):
        super().__init__(numero_pedido, fecha_hora, items, estado, cliente)
        
        # Atributos específicos de pedidos en salón
        self.numero_mesa = numero_mesa
        self.num_comensales = num_comensales
        self.mesero_asignado = mesero_asignado
        self.storage = storage or JSONStorage()
        self.pedidos = self.storage.load_Pedido()
    
        # -------------------------
    # MÉTODOS PRIVADOS / POLIMÓRFICOS
    # -------------------------

    def __aplicar_propina(self) -> float:
        """Calcula propina sugerida del 10% sobre el subtotal"""
        return self.obtener_subtotal() * 0.10

    def calcular_total(self) -> float:
        """Total = Subtotal + Impuesto + Propina"""
        subtotal = self.obtener_subtotal()
        impuesto = self.obtener_impuesto()
        propina = self.__aplicar_propina()
        return subtotal + impuesto + propina

    def tiempo_estimado_entrega(self) -> int:
        """Tiempo estimado = 4 minutos por cada item"""
        num_items = sum(item["cantidad"] for item in self.obtener_items())
        return num_items * 4

    def to_dict(self):
        # Empieza con lo que hace la clase padre
        base = super().to_dict()
        # Agrega los atributos propios y cálculos
        base.update({
            "numero_mesa": self.numero_mesa,
            "num_comensales": self.num_comensales,
            "mesero_asignado": self.mesero_asignado,
            "propina": self.__aplicar_propina(),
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
            numero_mesa=data["numero_mesa"],
            num_comensales=data["num_comensales"],
            mesero_asignado=data["mesero_asignado"]
        )


