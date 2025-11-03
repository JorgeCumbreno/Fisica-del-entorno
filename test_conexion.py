import sys
sys.path.append(r"C:\Program Files\CoppeliaRobotics\CoppeliaSimEdu\programming\zmqRemoteApi\python")

from coppeliasim_zmqremoteapi_client.asyncio import RemoteAPIClient
import asyncio

async def main():
    print("Intentando conectar con CoppeliaSim...")

    client = RemoteAPIClient()
    sim = await client.getObject('sim')

    print("✅ Conectado correctamente a CoppeliaSim")
    tiempo = await sim.getSimulationTime()
    print("Tiempo de simulación:", tiempo)

asyncio.run(main())
