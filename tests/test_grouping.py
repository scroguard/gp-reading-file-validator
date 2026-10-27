from rsvalidator.grouping import meter_label


def test_meter_label():
    assert meter_label([]) == "no meter number"
    assert meter_label(["", ""]) == "no meter number"
    assert meter_label(["M1"]) == "meter # M1"
    assert meter_label(["M1", "M2", "M1", ""]) == "meters # M1, M2"
    assert meter_label([f"M{i}" for i in range(8)]) == "meters # M0, M1, M2, M3, M4 and 3 more"
