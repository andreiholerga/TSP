from services.city_services import CityServices
from repository.cities import CitiesFile
from core.city import City

class ConsoleUI:
    def __init__(self, filepath):
        self.__cities_repo = CitiesFile(filepath)
        self.__city_services = CityServices(self.__cities_repo)

    def start(self):
        for city in self.__city_services.get_cities():
            print(city)
        for city in self.__city_services.get_cities():
            for city2 in self.__city_services.get_cities():
                if(city<city2):
                    print(f"{city.get_id()}-{city2.get_id()}: {self.__city_services.get_distance(city,city2)}")


if(__name__=="__main__"):
    filepath = "data/berlin52.tsp"
    console = ConsoleUI(filepath)
    console.start()