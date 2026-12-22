import pytest
from core.city import City

class TestCityClass:
    def test_init(self):
        city = City(1, 1.5, 2.5)
        assert city._City__id == 1
        assert city._City__x == 1.5
        assert city._City__y == 2.5
        assert len(city._City__distances) == 0

    def test_eq(self):
        city = City(1, 1, 1)
        city2 = City(2, 1, 2)
        city3 = City(1,1,1)
        assert city!=city2
        assert city==city3

    def test_lt(self):
        city = City(1,1.0,1.0)
        city2 = City(2,1.0,1.0)
        assert city<city2
    
    def test_gt(self):
        city = City(1,1.0,1.0)
        city2 = City(2,1.0,1.0)
        assert city2>city

    def test_str(self):
        city = City(1,1.0,1.0)
        assert str(city)=="id: 1 | X: 1.0 | Y: 1.0"
    
    def test_get_id(self):
        city = City(1, 1.5, 2.5)
        assert city.get_id() == 1

    def test_get_x(self):
        city = City(1, 1.5, 2.5)
        assert city.get_x() == 1.5

    def test_get_y(self):
        city = City(1, 1.5, 2.5)
        assert city.get_y() == 2.5

    def test_add_distance(self):
        city = City(1, 1, 1)
        city2 = City(2, 1, 2)
        city.add_distance(city2, 1.0)
        assert len(city._City__distances) == 1
        assert city._City__distances[city2.get_id()] == 1
        try:
            city.add_distance(city2, 1.0)
            assert False
        except:
            assert True


    def test_get_distance(self):
        city = City(1, 1, 1)
        city2 = City(2, 1, 2)
        city.add_distance(city2, 1.0)
        assert city.get_distance(city2) == 1
        try:
            city2.get_distance(city)
            assert False
        except:
            assert True
