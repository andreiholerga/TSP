from repository.cities import CitiesFile

class CityServices:
    def __init__(self, cities_repo: CitiesFile):
        self.__cities_repo = cities_repo

    def add_city(self, city):
        self.__cities_repo.add_city(city)

    def get_cities(self):
        return self.__cities_repo.get_cities()

    def get_distance(self, city1, city2):
        return self.__cities_repo.get_distance(city1, city2)

    

    