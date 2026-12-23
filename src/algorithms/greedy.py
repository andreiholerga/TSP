from core.city import City

def greedy(cities:list):
    """
    Inspired from:

    Ant Colony Optimization: An Advanced Approach
to the Traveling Salesman Problem
Bronwen May, Elizabeth Greer, Griffin Holt, Kenneth Vargas
C S 312: Algorithm Design & Analysis - Sec. 001 - Team 17
Brigham Young University
Provo, UT, USA

"""
    best_path = []
    best_path_cost=-1
    for city in cities:
        partial_path = [city]
        current_cost = 0
        u = city
        while(len(partial_path)<=len(cities)):
            connected_cities = [i for i in cities if i not in partial_path]
            if(len(connected_cities)==0):
                
                if(len(partial_path)==len(cities)):
                    current_cost+=partial_path[0].get_distance(partial_path[-1])
                    if(current_cost<best_path_cost or best_path_cost==-1):
                        best_path_cost = current_cost
                        best_path = partial_path[:]
                break
            else:
                v = connected_cities[0]
                min_cost = u.get_distance(v)
                for c_city in connected_cities:
                    c_cost = u.get_distance(c_city)
                    if(c_cost<min_cost):
                        min_cost=c_cost
                        v=c_city

                partial_path.append(v)
                current_cost += min_cost
                u=v
    return best_path_cost

    