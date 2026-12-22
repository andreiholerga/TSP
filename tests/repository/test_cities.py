import pytest
from repository.cities import Cities
from core.city import City
from math import sqrt

class TestCitiesClass:
    def test_init(self):
        cities = Cities()
        assert len(cities._Cities__cities) == 0

    def test_add_city(self):
        cities = Cities()
        city = City(1, 1.5, 2.5)
        city2 = City(1, 2.5, 3.5)
        cities.add_city(city)
        assert len(cities._Cities__cities) == 1
        try:
            cities.add_city(city2)
            assert False
        except:
            assert True

        city3 = City(2,1.5,2)
        cities.add_city(city3)
        assert len(cities._Cities__cities) == 2
        assert city.get_distance(city3) == cities._Cities__compute_distance(city,city3)
        assert city.get_distance(city3) == city3.get_distance(city)

    def test_compute_distance(self):
        cities = Cities()
        city = City(1,0,0)
        city2 = City(2,3,4)
        assert cities._Cities__compute_distance(city, city2) == 5.0

    def test_get_cities(self):
        cities = Cities()
        assert len(cities.get_cities()) == 0
        city = City(1,2,3)
        cities.add_city(city)
        assert len(cities.get_cities()) == 1
        assert cities.get_cities()[0]==city

    def test_get_distance(self):
        cities = Cities()
        city = City(1,0,0)
        city2 = City(2,3,4)
        cities.add_city(city)
        cities.add_city(city2)
        assert cities.get_distance(city,city2)==cities.get_distance(city2,city)
        assert cities.get_distance(city,city2)==5