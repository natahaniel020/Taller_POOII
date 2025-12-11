from ..models.Sistemas_pedidos import Pedido
from ..storage.json_storage import Pedido
from datetime import datetime

class PedidoDelivery(Pedido):
    """
    Pedido con entrega a domicilio.
    Incluye costo de envío y tiempo de viaje según distancia.
    """
    
    def __init__(self, numero_pedido: int, fecha_hora: datetime, items: list, estado: str,
                 cliente: str, direccion_entrega: str, repartidor: str, costo_envio: float,
                 distancia_kilometros: int):
        super().__init__(numero_pedido, fecha_hora, items, estado, cliente)
        
        # Atributos específicos de delivery
        self.direccion_entrega = direccion_entrega
        self.distancia_kilometros = distancia_kilometros
        self.repartidor = repartidor
        self.costo_envio = costo_envio
    
    def __calcular_tiempo_viaje(self) -> int:
        """Calcula tiempo de viaje: 5 minutos por kilómetro (método privado)"""
        return self.distancia_kilometros * 5
    
    def calcular_total(self) -> float:
        """
        Total = Subtotal + Impuesto + Costo de envío
        """
        subtotal = self.obtener_subtotal()
        impuesto = self.obtener_impuesto()
        return subtotal + impuesto + self.costo_envio
    
    def tiempo_estimado_entrega(self) -> int:
        """
        Tiempo = Preparación (4 min/item) + Empaque (2 min/item) + Viaje (5 min/km)
        """
        num_items = sum(item["cantidad"] for item in self.obtener_items())
        tiempo_preparacion = num_items * 4
        tiempo_empaque = num_items * 2
        tiempo_viaje = self.__calcular_tiempo_viaje()
        return tiempo_preparacion + tiempo_empaque + tiempo_viaje
    
    # ✅ AGREGADO: Método to_dict()
    def to_dict(self):
        """Convierte el objeto a diccionario para serialización JSON"""
        base = super().to_dict()
        base.update({
            "direccion_entrega": self.direccion_entrega,
            "distancia_kilometros": self.distancia_kilometros,
            "repartidor": self.repartidor,
            "costo_envio": self.costo_envio,
            "tiempo_viaje": self.__calcular_tiempo_viaje(),
            "total": self.calcular_total(),
            "tiempo_entrega": self.tiempo_estimado_entrega()
        })
        return base
    
    # ✅ AGREGADO: Método from_dict()
    @classmethod
    def from_dict(cls, data):
        """Crea una instancia de PedidoDelivery desde un diccionario"""
        return cls(
            numero_pedido=data["numero_pedido"],
            fecha_hora=datetime.fromisoformat(data["fecha_hora"]),
            items=data["items"],
            estado=data["estado"],
            cliente=data["cliente"],
            direccion_entrega=data["direccion_entrega"],
            repartidor=data["repartidor"],
            costo_envio=data["costo_envio"],
            distancia_kilometros=data["distancia_kilometros"]
        )