from services.city_services import CityServices
from repository.cities import CitiesFile
from core.city import City
from algorithms.greedy import greedy

class ConsoleUI:
    def __init__(self, filepath):
        self.__cities_repo = CitiesFile(filepath)
        self.__city_services = CityServices(self.__cities_repo)

    def start(self):
        for city in self.__city_services.get_cities():
            print(city)
        print(greedy(self.__city_services.get_cities()))

        

    


if(__name__=="__main__"):
    filepath = "data/berlin52.tsp"
    console = ConsoleUI(filepath)
    console.start()