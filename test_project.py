from project import (
    Tank,
    calculate_initial_stock,
    calculate_current_stock,
    calculate_total_production_and_shipping,
    calculate_ullage,
    validate_tank_properties,
)


def test_Tank_init():
    tank = Tank(10, 5, 2)
    assert tank._total_level == 10
    assert tank._water_level == 5
    assert tank.eq_volume == 2

    try:
        tank = Tank(10, 15, 2)
    except ValueError:
        pass
    else:
        assert "Water level cannot be greater than total level"

    try:
        tank = Tank(10, -5, 2)
    except ValueError:
        pass
    else:
        assert "Water level, total level and equivalent volume must be positive"


def test_Tank_water_stock():
    tank = Tank(10, 5, 2)
    assert tank.water_stock() == 10


def test_Tank_condensate_stock():
    tank = Tank(10, 5, 2)
    assert tank.condensate_stock() == 10


def test_calculate_initial_stock():
    tank_data = [(10, 5, 2, 8, 4, 6, 3), (20, 10, 3, 15, 7, 12, 5)]
    initial_condensate_volume, initial_water_volume = calculate_initial_stock(tank_data)
    assert initial_condensate_volume == (8 - 4) * 2 + (15 - 7) * 3
    assert initial_water_volume == 4 * 2 + 7 * 3


def test_calculate_current_stock():
    tank_data = [(10, 5, 2, 8, 4, 6, 3), (20, 10, 3, 15, 7, 12, 5)]
    current_condensate_volume, current_water_volume = calculate_current_stock(tank_data)
    assert current_condensate_volume == (6 - 3) * 2 + (12 - 5) * 3
    assert current_water_volume == 3 * 2 + 5 * 3


def test_calculate_total_production_and_shipping():
    tank_data = [
        (10, 2, 100, 8, 4, 6, 3),
        (12, 3, 150, 12, 5, 15, 7),
    ]
    (
        total_condensate_production,
        total_water_production,
        total_condensate_shipping,
        total_water_shipping,
    ) = calculate_total_production_and_shipping(tank_data)
    assert total_condensate_production == ((15 - 7) - (12 - 5)) * 150
    assert total_water_production == (7 - 5) * 150
    assert total_condensate_shipping == ((8 - 4) - (6 - 3)) * 100
    assert total_water_shipping == (4 - 3) * 100


def test_calculate_ullage():
    tank_data = [(10, 5, 2, 8, 4, 6, 3), (20, 10, 3, 15, 7, 12, 5)]
    current_free_volume, total_capacity = calculate_ullage(tank_data)
    assert current_free_volume == ((10 - 6) * 2) + ((20 - 12) * 3)
    assert total_capacity == (10 * 2) + (20 * 3)


def test_validate_tank_properties():
    assert validate_tank_properties(2, 1, 0.5, 1.5, 1, 1.5, 1) == None

    try:
        validate_tank_properties(1, 2, 0.5, 1.5, 1, 1.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Max level must be greater than min level."

    try:
        validate_tank_properties(2, 1, -0.5, 1.5, 1, 1.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Equivalent volume must be positive."

    try:
        validate_tank_properties(2, 1, 0.5, 3, 1, 1.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Initial total level must be between min and max levels."

    try:
        validate_tank_properties(2, 1, 0.5, 1.5, -1, 1.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Initial water level must be between min and max levels."

    try:
        validate_tank_properties(2, 1, 0.5, 1.5, 1, -0.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Current total level must be between min and max levels."

    try:
        validate_tank_properties(2, 1, 0.5, 1.5, 1, 2.5, 1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Current water level must be between min level and current total level."

    try:
        validate_tank_properties(2, 1, 0.5, 1.5, 1, 1.5, -1)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert "Current water level must be between min level and current total level."
