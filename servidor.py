import asyncio
import websockets

# 1. EL CAMBIO PRINCIPAL: Creamos un "directorio" para guardar a todos los clientes conectados
clientes_conectados = set()

async def manejador_conexiones(websocket):
    # Cuando alguien entra, lo anotamos en nuestro directorio
    clientes_conectados.add(websocket)
    print(f"🟢 ¡Un nuevo cliente se ha conectado! Total en la sala: {len(clientes_conectados)}")
    
    try:
        async for mensaje in websocket:
            print(f"📩 Mensaje recibido en el servidor: {mensaje}")
            
            # 2. EL ALTAVOZ: Si hay clientes conectados, les enviamos el mensaje a TODOS
            if clientes_conectados:
                # websockets.broadcast es una función mágica que envía el mensaje a la lista completa de clientes
                websockets.broadcast(clientes_conectados, f"Un usuario dice: {mensaje}")
                print("📢 Mensaje retransmitido a toda la sala.")
                
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # 3. LIMPIEZA: Si el cliente se va, lo borramos del directorio
        clientes_conectados.remove(websocket)
        print(f"🔴 Un cliente se fue. Quedan en la sala: {len(clientes_conectados)}")

async def main():
    print("🚀 Iniciando Servidor de CHAT GRUPAL...")
    print("📡 Escuchando en la dirección: ws://localhost:8765")
    async with websockets.serve(manejador_conexiones, "localhost", 8765):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())