def generar_reporte_ventas(ventas):
    """Genera un reporte de ventas mensual"""
    if not ventas:
        return {'error': 'No hay datos de ventas'}
    
    total = sum([v['monto'] for v in ventas])
    cantidad = len(ventas)
    promedio = total / cantidad
    
    return {
        'total': total,
        'cantidad': cantidad,
        'promedio': promedio
    }

def exportar_csv(datos, nombre_archivo):
    """Exporta datos a archivo CSV"""
    print(f"Exportando a {nombre_archivo}")
    return True

def exportar_pdf(datos, nombre_archivo):
    """Exporta datos a archivo PDF"""
    print(f"Exportando PDF a {nombre_archivo}")
    return True