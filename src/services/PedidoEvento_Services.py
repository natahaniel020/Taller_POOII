from ..models.Sistemas_pedidos import Pedido
from ..storage.json_storage import Pedido
from datetime import datetime

class PedidoEvento(Pedido):
    """
    Pedido para eventos con menú fijo.
    Precio por persona menos anticipo. Incluye menú básico o premium.
    """
    
    def __init__(self, numero_pedido: int, fecha_hora: datetime, items: list, estado: str,
                 cliente: str, num_personas: int, menu_fijo: str, anticipo: float,
                 fecha_evento: datetime):
        super().__init__(numero_pedido, fecha_hora, items, estado, cliente)
        
        # Atributos específicos de eventos
        self.num_personas = num_personas
        self.menu_fijo = menu_fijo
        self.anticipo = anticipo
        self.fecha_evento = fecha_evento
        self.__precio_persona = 50000  # Precio base por persona
        
        # Configurar menú automáticamente
        self.__elegir_menu_fijo()
    
    def __elegir_menu_fijo(self) -> None:
        """
        Configura items automáticamente según el tipo de menú elegido (método privado).
        - Básico: Hamburguesa + Refresco
        - Premium: Filete + Vino
        """
        menus = {
            "basico": [
                {"nombre": "Hamburguesa", "precio": 15000, "cantidad": self.num_personas},
                {"nombre": "Refresco", "precio": 3500, "cantidad": self.num_personas}
            ],
            "premium": [
                {"nombre": "Filete", "precio": 30000, "cantidad": self.num_personas},
                {"nombre": "Vino", "precio": 10000, "cantidad": self.num_personas}
            ]
        }
        
        items_menu = menus.get(self.menu_fijo.lower(), [])
        if items_menu:
            self.agregar_item(items_menu)
    
    def calcular_total(self) -> float:
        """
        Total = (Precio por persona × Num. personas) - Anticipo
        """
        precio_evento = self.__precio_persona * self.num_personas
        return precio_evento - self.anticipo
    
    def tiempo_estimado_entrega(self) -> int:
        """
        Tiempo = 120 min base + (3 min por persona)
        """
        tiempo_base = 120  # 2 horas base para preparar evento
        tiempo_por_persona = self.num_personas * 3
        return tiempo_base + tiempo_por_persona
    
    def to_dict(self):
        # Empieza con lo que hace la clase padre
        base = super().to_dict()
        # Agrega los atributos propios y cálculos
        base.update({
            # ✅ CORRECCIONES:
            "num_personas": self.num_personas,
            "menu_fijo": self.menu_fijo,  # Estaba incompleto: self.
            "anticipo": self.anticipo,
            "fecha_evento": self.fecha_evento.isoformat(),  # Convertir a string
            "precio_por_persona": self.__precio_persona,  # Era asignación (=) no lectura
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
            # ✅ CORRECCIONES: Parámetros correctos para PedidoEvento
            num_personas=data["num_personas"],
            menu_fijo=data["menu_fijo"],
            anticipo=data["anticipo"],
            fecha_evento=datetime.fromisoformat(data["fecha_evento"])
        )
