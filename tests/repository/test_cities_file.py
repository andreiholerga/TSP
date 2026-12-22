import pytest
from repository.cities import CitiesFile
from core.city import City
import os

class TestCitiesFile:
    def test_init(self, tmp_path):
        file = tmp_path / "testfile.txt"
        filepath = str(file)
        file.write_text("1 565.0 575.0")

        cities = CitiesFile(filepath)
        assert len(cities.get_cities()) == 1
        assert cities.get_cities()[0].get_id() == 1
        assert cities.get_cities()[0].get_x() == 565.0
        assert cities.get_cities()[0].get_y() == 575.0

    def test_2_cities(self, tmp_path):
        file = tmp_path / "testfile.txt"
        filepath = str(file)
        file.write_text("1 565.0 575.0\n2 25.0 185.0")

        cities = CitiesFile(filepath)
        assert len(cities.get_cities()) == 2
        assert cities.get_cities()[0].get_id() == 1
        assert cities.get_cities()[0].get_x() == 565.0
        assert cities.get_cities()[0].get_y() == 575.0
        assert cities.get_cities()[1].get_id() == 2
        assert cities.get_cities()[1].get_x() == 25.0
        assert cities.get_cities()[1].get_y() == 185.0
        assert cities.get_cities()[0].get_distance(cities.get_cities()[1]) == cities.get_cities()[1].get_distance(cities.get_cities()[0])
