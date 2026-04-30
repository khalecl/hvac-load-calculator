import pytest
from building import get_building_properties, get_fenestration_properties


def test_get_building_properties_happy():
    data = {"building_type": "office"}
    props = get_building_properties("office", data)
    assert "wall_u_value" in props
    assert props["wall_u_value"] == 0.28


def test_get_building_properties_override():
    data = {"building_type": "office", "wall_u_value": 0.20}
    props = get_building_properties("office", data)
    assert props["wall_u_value"] == 0.20


def test_get_building_properties_unknown():
    with pytest.raises(KeyError):
        get_building_properties("warehouse", {})


def test_get_fenestration_properties_happy():
    props = get_fenestration_properties("double low-E")
    assert props["u_value"] == 1.8
    assert props["shgc"] == 0.35


def test_get_fenestration_properties_unknown():
    with pytest.raises(KeyError):
        get_fenestration_properties("quadruple")
