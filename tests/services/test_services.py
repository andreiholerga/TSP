import pytest
from services.city_services import CityServices
from repository.cities import CitiesFile
from core.city import City
from math import sqrt

class TestCityServicesClass:
    def test_init(self,tmp_path):
        f = tmp_path / "file.txt"
        f.write_text("")
        filepath = str(f)
        cities = CitiesFile(filepath)
        city_services = CityServices(cities)
        assert isinstance(city_services._CityServices__cities_repo, CitiesFile)

    def test_add_city(self ,tmp_path):
        f = tmp_path / "file.txt"
        f.write_text("")
        filepath = str(f)
        cities = CitiesFile(filepath)
        city_services = CityServices(cities)
        city = City(1, 1.5, 2.5)
        city2 = City(1, 2.5, 3.5)
        city_services.add_city(city)
        assert len(city_services._CityServices__cities_repo.get_cities()) == 1
        try:
            city_services.add_city(city2)
            assert False
        except:
            assert True

        city3 = City(2,1.5,2)
        city_services.add_city(city3)
        assert len(city_services._CityServices__cities_repo.get_cities()) == 2
        assert city.get_distance(city3) == city3.get_distance(city)


    def test_get_cities(self ,tmp_path):
        f = tmp_path / "file.txt"
        filepath = str(f)
        f.write_text("")
        cities = CitiesFile(filepath)
        city_services = CityServices(cities)
        assert len(city_services.get_cities()) == 0
        city = City(1,2,3)
        city_services.add_city(city)
        assert len(city_services.get_cities()) == 1
        assert city_services.get_cities()[0]==city

    def test_get_distance(self ,tmp_path):
        f = tmp_path / "file.txt"
        filepath = str(f)
        f.write_text("")
        cities = CitiesFile(filepath)
        city_services = CityServices(cities)
        city = City(1,0,0)
        city2 = City(2,3,4)
        city_services.add_city(city)
        city_services.add_city(city2)
        assert city_services.get_distance(city,city2)==city_services.get_distance(city2,city)
        assert city_services.get_distance(city,city2)==5
