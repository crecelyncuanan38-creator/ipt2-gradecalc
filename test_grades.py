import pytest
from grades import compute_final_grade, remark


# Normal values (parametrize)
@pytest.mark.parametrize("prelim, midterm, finals, expected", [
    (80, 80, 80, 80.0),     # 24 + 24 + 32
    (70, 80, 90, 81.0),     # 21 + 24 + 36
    (60, 70, 80, 71.0),     # 18 + 21 + 32
    (90, 85, 95, 90.5),     # 27 + 25.5 + 38
])
def test_normal_values(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


# Zero and 100
def test_all_zero():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.0)


def test_all_hundred():
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.0)


# Boundaries of remark() (parametrize)
@pytest.mark.parametrize("grade, expected", [
    (74.99, "FAILED"),
    (75, "PASSED"),
    (75.01, "PASSED"),
    (0, "FAILED"),
    (100, "PASSED"),
])
def test_remark_boundaries(grade, expected):
    assert remark(grade) == expected


# Invalid scores
@pytest.mark.parametrize("prelim, midterm, finals", [
    (-1, 80, 80),
    (101, 80, 80),
    (80, -1, 80),
    (80, 101, 80),
    (80, 80, -1),
    (80, 80, 101),
])
def test_invalid_scores(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)
def test_passing_grade_example():
    assert compute_final_grade(75, 75, 75) == pytest.approx(75.0)
    assert remark(75) == "PASSED"
def test_temporary_failure():
    assert 1 == 0