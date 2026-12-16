from datetime import date
def calcular_costo_reserva(precio_noche, fecha_entrada, fecha_salida):
    """..."""
    if precio_noche <= 0:
        raise ValueError("El precio por noche debe ser mayor que cero.")

    noches = (fecha_salida - fecha_entrada).days
    return precio_noche * noches

    if precio_noche <= 0:
        raise ValueError("El precio por noche debe ser mayor que cero.")

    if fecha_salida <= fecha_entrada:
        raise ValueError("La fecha de salida debe ser posterior a la fecha de entrada.")

    noches = (fecha_salida - fecha_entrada).days
    return precio_noche * noches


def calcular_costo_reserva(precio_noche, fecha_entrada, fecha_salida):
    """
    Calcula el costo total de una reserva.

    Args:
        precio_noche (float): precio por noche de la habitación.
        fecha_entrada (date): fecha de ingreso del huésped.
        fecha_salida (date): fecha de salida del huésped.

    Returns:
        float: costo total de la estadía.
    """
    noches = (fecha_salida - fecha_entrada).days
    return precio_noche * noches

    