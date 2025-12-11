# ========================================
# ui/menu_principal.py
# ========================================
"""
Menú principal del sistema de pedidos.
Maneja la interacción con el usuario y coordina todas las operaciones.
"""

from datetime import datetime, timedelta
import os
import sys

# Importaciones de servicios
from src.services.PedidoSalon_Services import PedidoSalon
from src.services.PedidoParaLlevar_Service import PedidoParaLlevar
from src.services.PedidoEvento_Services import PedidoEvento
from src.services.PedidoDelivery_Services import PedidoDelivery
from src.storage.json_storage import JSONStorage


class MenuPrincipal:
    """Clase que maneja toda la interfaz de usuario del sistema"""
    
    def __init__(self):
        self.storage = JSONStorage()
        self.pedidos = self.storage.load_Pedido()
        self.numero_pedido_actual = len(self.pedidos) + 1
    
    def limpiar_pantalla(self):
        """Limpia la consola según el sistema operativo"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\n⏸️  Presiona Enter para continuar...")
    
    def mostrar_encabezado(self, titulo):
        """Muestra un encabezado decorado"""
        self.limpiar_pantalla()
        print("═" * 60)
        print(f"    {titulo}")
        print("═" * 60)
        print()
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal del sistema"""
        while True:
            self.mostrar_encabezado(" SISTEMA DE GESTIÓN DE PEDIDOS")
            
            print("1️⃣  Crear Nuevo Pedido")
            print("2️⃣  Ver Todos los Pedidos")
            print("3️⃣  Buscar Pedido por Número")
            print("4️⃣  Actualizar Estado de Pedido")
            print("5️⃣  Estadísticas y Reportes")
            print("6️⃣  Guardar y Salir")
            print("0️⃣  Salir sin Guardar")
            print()
            
            opcion = input("Selecciona una opción: ").strip()
            
            if opcion == "1":
                self.menu_crear_pedido()
            elif opcion == "2":
                self.ver_todos_pedidos()
            elif opcion == "3":
                self.buscar_pedido()
            elif opcion == "4":
                self.actualizar_estado_pedido()
            elif opcion == "5":
                self.mostrar_estadisticas()
            elif opcion == "6":
                self.guardar_y_salir()
                break
            elif opcion == "0":
                print("\n ¡Hasta luego!")
                break
            else:
                print("\n Opción inválida")
                self.pausar()
    
    def menu_crear_pedido(self):
        """Submenú para seleccionar el tipo de pedido a crear"""
        self.mostrar_encabezado(" CREAR NUEVO PEDIDO")
        
        print("Selecciona el tipo de pedido:")
        print()
        print("1 Pedido en Salón")
        print("2  Pedido Para Llevar")
        print("3  Pedido para Evento")
        print("4  Pedido Delivery")
        print("0  Volver")
        print()
        
        opcion = input("Opción: ").strip()
        
        if opcion == "1":
            self.crear_pedido_salon()
        elif opcion == "2":
            self.crear_pedido_para_llevar()
        elif opcion == "3":
            self.crear_pedido_evento()
        elif opcion == "4":
            self.crear_pedido_delivery()
        elif opcion == "0":
            return
        else:
            print("\n Opción inválida")
            self.pausar()
    
    # ========================================
    # CREAR PEDIDO EN SALÓN
    # ========================================
    def crear_pedido_salon(self):
        """Crea un pedido para consumo en el restaurante"""
        self.mostrar_encabezado("🪑 CREAR PEDIDO EN SALÓN")
        
        try:
            cliente = input("Nombre del cliente: ").strip()
            numero_mesa = int(input("Número de mesa: "))
            num_comensales = int(input("Número de comensales: "))
            mesero = input("Mesero asignado: ").strip()
            
            items = self.agregar_items()
            
            if not items:
                print("\n  No se agregaron items. Pedido cancelado.")
                self.pausar()
                return
            
            pedido = PedidoSalon(
                numero_pedido=self.numero_pedido_actual,
                fecha_hora=datetime.now(),
                items=items,
                estado="pendiente",
                cliente=cliente,
                numero_mesa=numero_mesa,
                num_comensales=num_comensales,
                mesero_asignado=mesero
            )
            
            self.pedidos.append(pedido)
            self.numero_pedido_actual += 1
            
            self.mostrar_resumen_pedido(pedido)
            
        except ValueError:
            print("\n Error: Ingresa valores numéricos válidos")
            self.pausar()
        except Exception as e:
            print(f"\n Error al crear pedido: {e}")
            self.pausar()
    
    # ========================================
    # CREAR PEDIDO PARA LLEVAR
    # ========================================
    def crear_pedido_para_llevar(self):
        """Crea un pedido para llevar"""
        self.mostrar_encabezado("🛍️  CREAR PEDIDO PARA LLEVAR")
        
        try:
            cliente = input("Nombre del cliente: ").strip()
            
            print("\n Hora de recogida:")
            horas = int(input("  Horas desde ahora: "))
            minutos = int(input("  Minutos adicionales: "))
            hora_recogida = datetime.now() + timedelta(hours=horas, minutes=minutos)
            
            empaque = input("\n¿Requiere empaque especial? (s/n): ").lower() == 's'
            
            items = self.agregar_items()
            
            if not items:
                print("\n No se agregaron items. Pedido cancelado.")
                self.pausar()
                return
            
            pedido = PedidoParaLlevar(
                numero_pedido=self.numero_pedido_actual,
                fecha_hora=datetime.now(),
                items=items,
                estado="pendiente",
                cliente=cliente,
                hora_de_recogida=hora_recogida,
                empaque_especial=empaque
            )
            
            self.pedidos.append(pedido)
            self.numero_pedido_actual += 1
            
            self.mostrar_resumen_pedido(pedido)
            
        except ValueError:
            print("\n Error: Ingresa valores numéricos válidos")
            self.pausar()
        except Exception as e:
            print(f"\n Error al crear pedido: {e}")
            self.pausar()
    
    # ========================================
    # CREAR PEDIDO EVENTO
    # ========================================
    def crear_pedido_evento(self):
        """Crea un pedido para evento"""
        self.mostrar_encabezado(" CREAR PEDIDO PARA EVENTO")
        
        try:
            cliente = input("Nombre del cliente/empresa: ").strip()
            num_personas = int(input("Número de personas: "))
            
            print("\n Selecciona el menú:")
            print("1. Básico (Hamburguesa + Refresco)")
            print("2. Premium (Filete + Vino)")
            opcion_menu = input("Opción: ").strip()
            
            menu_fijo = "basico" if opcion_menu == "1" else "premium"
            
            anticipo = float(input("\nAnticipo pagado: $"))
            
            print("\n Fecha del evento:")
            dias = int(input("  Días desde hoy: "))
            fecha_evento = datetime.now() + timedelta(days=dias)
            
            pedido = PedidoEvento(
                numero_pedido=self.numero_pedido_actual,
                fecha_hora=datetime.now(),
                items=[],  # Se llenan automáticamente por el menú
                estado="pendiente",
                cliente=cliente,
                num_personas=num_personas,
                menu_fijo=menu_fijo,
                anticipo=anticipo,
                fecha_evento=fecha_evento
            )
            
            self.pedidos.append(pedido)
            self.numero_pedido_actual += 1
            
            self.mostrar_resumen_pedido(pedido)
            
        except ValueError:
            print("\n Error: Ingresa valores numéricos válidos")
            self.pausar()
        except Exception as e:
            print(f"\n Error al crear pedido: {e}")
            self.pausar()
    
    # ========================================
    # CREAR PEDIDO DELIVERY
    # ========================================
    def crear_pedido_delivery(self):
        """Crea un pedido con entrega a domicilio"""
        self.mostrar_encabezado("🚴 CREAR PEDIDO DELIVERY")
        
        try:
            cliente = input("Nombre del cliente: ").strip()
            direccion = input("Dirección de entrega: ").strip()
            distancia = int(input("Distancia en kilómetros: "))
            repartidor = input("Repartidor asignado: ").strip()
            
            # Calcular costo de envío (ejemplo: $2000 por km)
            costo_envio = distancia * 2000
            print(f"\n Costo de envío calculado: ${costo_envio:,}")
            
            items = self.agregar_items()
            
            if not items:
                print("\n  No se agregaron items. Pedido cancelado.")
                self.pausar()
                return
            
            pedido = PedidoDelivery(
                numero_pedido=self.numero_pedido_actual,
                fecha_hora=datetime.now(),
                items=items,
                estado="pendiente",
                cliente=cliente,
                direccion_entrega=direccion,
                repartidor=repartidor,
                costo_envio=costo_envio,
                distancia_kilometros=distancia
            )
            
            self.pedidos.append(pedido)
            self.numero_pedido_actual += 1
            
            self.mostrar_resumen_pedido(pedido)
            
        except ValueError:
            print("\n Error: Ingresa valores numéricos válidos")
            self.pausar()
        except Exception as e:
            print(f"\n Error al crear pedido: {e}")
            self.pausar()
    
    # ========================================
    # AGREGAR ITEMS AL PEDIDO
    # ========================================
    def agregar_items(self):
        """Permite agregar items al pedido de forma interactiva"""
        print("\n" + "─" * 60)
        print(" AGREGAR ITEMS AL PEDIDO")
        print("─" * 60)
        
        items = []
        
        while True:
            print(f"\nItem #{len(items) + 1}")
            nombre = input("  Nombre del producto (o 'fin' para terminar): ").strip()
            
            if nombre.lower() == 'fin':
                break
            
            try:
                precio = float(input("  Precio unitario: $"))
                cantidad = int(input("  Cantidad: "))
                
                items.append({
                    "nombre": nombre,
                    "precio": precio,
                    "cantidad": cantidad
                })
                
                print(f"   {cantidad}x {nombre} agregado")
                
            except ValueError:
                print("   Valores inválidos. Item no agregado.")
        
        return items
    
    # ========================================
    # MOSTRAR RESUMEN DEL PEDIDO
    # ========================================
    def mostrar_resumen_pedido(self, pedido):
        """Muestra un resumen detallado del pedido creado"""
        print("\n" + "═" * 60)
        print(" PEDIDO CREADO EXITOSAMENTE")
        print("═" * 60)
        
        print(f"\n Pedido #{pedido._Pedido__numero_pedido}")
        print(f" Cliente: {pedido._cliente}")
        print(f" Fecha: {pedido._Pedido__fecha_hora.strftime('%d/%m/%Y %I:%M %p')}")
        print(f" Estado: {pedido._Pedido__estado}")
        
        # Información específica según tipo
        tipo = pedido.__class__.__name__
        
        if tipo == "PedidoSalon":
            print(f" Mesa: {pedido.numero_mesa}")
            print(f" Comensales: {pedido.num_comensales}")
            print(f" Mesero: {pedido.mesero_asignado}")
        
        elif tipo == "PedidoParaLlevar":
            print(f" Hora de recogida: {pedido.hora_de_recogida.strftime('%I:%M %p')}")
            print(f" Empaque especial: {'Sí' if pedido.empaque_especial else 'No'}")
        
        elif tipo == "PedidoEvento":
            print(f" Personas: {pedido.num_personas}")
            print(f"  Menú: {pedido.menu_fijo.upper()}")
            print(f" Anticipo: ${pedido.anticipo:,.0f}")
            print(f" Fecha evento: {pedido.fecha_evento.strftime('%d/%m/%Y')}")
        
        elif tipo == "PedidoDelivery":
            print(f" Dirección: {pedido.direccion_entrega}")
            print(f" Repartidor: {pedido.repartidor}")
            print(f" Distancia: {pedido.distancia_kilometros} km")
        
        # Items del pedido
        print("\n ITEMS:")
        for item in pedido.obtener_items():
            print(f"  • {item['nombre']} x{item['cantidad']} - ${item['precio']:,} c/u")
        
        # Totales
        print("\n TOTALES:")
        print(f"  Subtotal: ${pedido.obtener_subtotal():,.0f}")
        
        if tipo == "PedidoSalon":
            propina = pedido._PedidoSalon__aplicar_propina()
            print(f"  Propina (10%): ${propina:,.0f}")
        elif tipo == "PedidoParaLlevar":
            descuento = pedido._PedidoParaLlevar__descuento()
            print(f"  Descuento (10%): -${descuento:,.0f}")
        elif tipo == "PedidoDelivery":
            print(f"  Costo envío: ${pedido.costo_envio:,.0f}")
        
        print(f"  Impuesto (5.51%): ${pedido.obtener_impuesto():,.0f}")
        print(f"  {'─' * 40}")
        print(f"  TOTAL: ${pedido.calcular_total():,.0f}")
        
        print(f"\n⏱  Tiempo estimado: {pedido.tiempo_estimado_entrega()} minutos")
        
        self.pausar()
    
    # ========================================
    # VER TODOS LOS PEDIDOS
    # ========================================
    def ver_todos_pedidos(self):
        """Muestra una lista de todos los pedidos"""
        self.mostrar_encabezado(" TODOS LOS PEDIDOS")
        
        if not self.pedidos:
            print("  No hay pedidos registrados")
            self.pausar()
            return
        
        for pedido in self.pedidos:
            tipo = pedido.__class__.__name__.replace("Pedido", "")
            print(f"\n#{pedido._Pedido__numero_pedido} | {tipo} | {pedido._cliente}")
            print(f"  Estado: {pedido._estado_cocina} | Total: ${pedido.calcular_total():,.0f}")
        
        self.pausar()
    
    # ========================================
    # BUSCAR PEDIDO
    # ========================================
    def buscar_pedido(self):
        """Busca un pedido por su número"""
        self.mostrar_encabezado(" BUSCAR PEDIDO")
        
        try:
            numero = int(input("Ingresa el número de pedido: "))
            
            for pedido in self.pedidos:
                if pedido._Pedido__numero_pedido == numero:
                    self.mostrar_resumen_pedido(pedido)
                    return
            
            print(f"\n No se encontró el pedido #{numero}")
            self.pausar()
            
        except ValueError:
            print("\n Número inválido")
            self.pausar()
    
    # ========================================
    # ACTUALIZAR ESTADO
    # ========================================
    def actualizar_estado_pedido(self):
        """Actualiza el estado de cocina de un pedido"""
        self.mostrar_encabezado(" ACTUALIZAR ESTADO DE PEDIDO")
        
        try:
            numero = int(input("Número de pedido: "))
            
            for pedido in self.pedidos:
                if pedido._Pedido__numero_pedido == numero:
                    print(f"\nEstado actual: {pedido._estado_cocina}")
                    print("\nNuevos estados:")
                    print("0. Pendiente")
                    print("1. En preparación")
                    print("2. Listo")
                    print("3. Entregado")
                    print("4. Cancelado")
                    
                    nuevo = int(input("\nSelecciona nuevo estado: "))
                    estado = pedido.actualizar_estado_cocina(nuevo)
                    
                    print(f"\n Estado actualizado a: {estado}")
                    self.pausar()
                    return
            
            print(f"\n No se encontró el pedido #{numero}")
            self.pausar()
            
        except ValueError:
            print("\n Valores inválidos")
            self.pausar()
    
    # ========================================
    # ESTADÍSTICAS
    # ========================================
    def mostrar_estadisticas(self):
        """Muestra estadísticas generales del sistema"""
        self.mostrar_encabezado(" ESTADÍSTICAS Y REPORTES")
        
        if not self.pedidos:
            print("  No hay datos para mostrar")
            self.pausar()
            return
        
        total_pedidos = len(self.pedidos)
        total_ventas = sum(p.calcular_total() for p in self.pedidos)
        
        # Contar por tipo
        tipos = {}
        for pedido in self.pedidos:
            tipo = pedido.__class__.__name__
            tipos[tipo] = tipos.get(tipo, 0) + 1
        
        # Contar por estado
        estados = {}
        for pedido in self.pedidos:
            estado = pedido._estado_cocina
            estados[estado] = estados.get(estado, 0) + 1
        
        print(f" Total de pedidos: {total_pedidos}")
        print(f" Ventas totales: ${total_ventas:,.0f}")
        print(f" Promedio por pedido: ${total_ventas/total_pedidos:,.0f}")
        
        print("\n Pedidos por tipo:")
        for tipo, cant in tipos.items():
            print(f"  • {tipo}: {cant}")
        
        print("\n Pedidos por estado:")
        for estado, cant in estados.items():
            print(f"  • {estado}: {cant}")
        
        self.pausar()
    
    # ========================================
    # GUARDAR Y SALIR
    # ========================================
    def guardar_y_salir(self):
        """Guarda todos los pedidos y sale del sistema"""
        print("\n Guardando pedidos...")
        
        if self.storage.save_pedidos(self.pedidos):
            print(" Datos guardados exitosamente")
        else:
            print(" Error al guardar. Los datos podrían perderse.")
        
        print("\n ¡Hasta luego!")
        self.pausar()
