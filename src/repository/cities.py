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

    def get_cities(self):
        return self.__cities

    def __compute_distance(self, first_city: City, second_city: City):
        return sqrt((first_city.get_x()-second_city.get_x())**2 + (first_city.get_y()-second_city.get_y())**2)


    