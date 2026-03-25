from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead, ClienteUpdate

# Simulamos que la BD guarda objetos tipo ClienteRead (con ID asignado)
db_clientes: List[ClienteRead] = []
id_counter = 1

def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo

def obtener_todos(
    skip: int, limit: int, nombre: Optional[str] = None, edad_min: Optional[int] = None, edad_max: Optional[int] = None
) -> List[ClienteRead]:
    # Primero aplicamos los filtros
    resultados = db_clientes
    if nombre:
        resultados = [c for c in resultados if nombre.lower() in c.nombre.lower()]
    if edad_min is not None:
        resultados = [c for c in resultados if c.edad >= edad_min]
    if edad_max is not None:
        resultados = [c for c in resultados if c.edad <= edad_max]
    
    # Luego paginación
    return resultados[skip : skip + limit]

def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None

def actualizar_total(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            cliente_actualizado = ClienteRead(id=id, **data.model_dump())
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None

def desactivar(id: int) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            cliente_actualizado = ClienteRead(**c_dict)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None

def evaluar_credito(id: int) -> Optional[dict]:
    cliente = obtener_por_id(id)
    if not cliente:
        return None

    aprobado = False
    limite = 0.0
    mensaje = "Crédito denegado por políticas de la empresa."

    if cliente.activo:
        if 18 <= cliente.edad <= 65 and cliente.ingresos > 1000:
            aprobado = True
            limite = cliente.ingresos * 1.5
            mensaje = "Crédito pre-aprobado exitosamente."
        else:
            mensaje = "No cumple con los requisitos mínimos de ingresos o edad."
    else:
        mensaje = "El cliente se encuentra inactivo."

    return {
        "aprobado": aprobado,
        "limite_credito": limite,
        "mensaje": mensaje,
    }
