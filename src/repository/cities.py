from core.city import City
from math import sqrt

class Cities:
    def __init__(self):
        self.__cities=[]

    def add_city(self, new_city: City):
        if(new_city in self.__cities):
            raise IndexError
        self.__cities.append(new_city)
        for city in self.__cities:
            if(city!=new_city):
                city.add_distance(new_city, self.__compute_distance(city,new_city))
                new_city.add_distance(city, city.get_distance(new_city))

    def get_distance(self, city1, city2):
        return city1.get_distance(city2)

    def get_cities(self):
        return self.__cities

    def __compute_distance(self, first_city: City, second_city: City):
        return sqrt((first_city.get_x()-second_city.get_x())**2 + (first_city.get_y()-second_city.get_y())**2)

    

class CitiesFile(Cities):

    def __init__(self, filepath):
        Cities.__init__(self)
        self.__filepath = filepath
        self.__read_data_from_file()

    def __read_data_from_file(self):
        with open(self.__filepath, "r") as file:
            for line in file:
                city_list = line.split()
                city = City(int(city_list[0]), float(city_list[1]), float(city_list[2]))
                self.add_city(city)
    