class City:
    def __init__(self, id: int, x: float, y: float):
        self.__id = id
        self.__x = x
        self.__y = y
        self.__distances = {}

    def __eq__(self, city:City):
        return self.__id == city.__id

    def __lt__(self, city:City):
        return self.__id<city.__id

    def __gt__(self, city:City):
        return self.__id>city.__id

    def __str__(self):
        return f"id: {self.__id} | X: {self.__x} | Y: {self.__y}"

    def get_id(self):
        return self.__id

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def get_distance(self, city: City):
        if(city.get_id() not in self.__distances):
            raise IndexError
        return self.__distances[city.get_id()]

    def add_distance(self, city: City, distance: float):
        if(city.get_id() not in self.__distances):
            self.__distances[city.get_id()] = distance
        else:
            raise IndexError
    
