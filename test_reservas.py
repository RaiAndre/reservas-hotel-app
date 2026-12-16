from datetime import date

import pytest

from reservas import calcular_costo_reserva


def test_calcula_costo_por_numero_de_noches():
    # 3 noches a 100 por noche = 300
    assert calcular_costo_reserva(100, date(2025, 1, 1), date(2025, 1, 4)) == 300


def test_precio_cero_lanza_value_error():
    with pytest.raises(ValueError, match="mayor que cero"):
        calcular_costo_reserva(0, date(2025, 1, 1), date(2025, 1, 4))


def test_precio_negativo_lanza_value_error():
    # Este es el criterio de aceptación del Issue #4
    with pytest.raises(ValueError, match="mayor que cero"):
        calcular_costo_reserva(-1, date(2025, 1, 1), date(2025, 1, 4))


def test_salida_igual_a_entrada_lanza_value_error():
    with pytest.raises(ValueError, match="posterior"):
        calcular_costo_reserva(100, date(2025, 1, 1), date(2025, 1, 1))


def test_salida_anterior_a_entrada_lanza_value_error():
    with pytest.raises(ValueError, match="posterior"):
        calcular_costo_reserva(100, date(2025, 1, 4), date(2025, 1, 1))