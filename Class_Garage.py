class Garage:
    def __init__(self,name,cars):
        self.name=name.strip()
        self.__cars=int(cars)
        self.__open=False
        self.__moves=0
        if self.__cars<0 or self.__cars>6:
            raise ValueError("Invalid number of cars")
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    def is_open(self):
        if self.__open:
            return True
        else:
            return False
    def open_door(self):
        if self.__open:
            print("Already open.")
        else:
            self.__open=True
            print("Door open.")
    def close_door(self):
        if self.__open:
            print("Door closed.")
            self.__open=False
        else:
            print("Already closed.")
    def __str__(self):
        if self.__open:
            d="open"
        else:
            d="closed"
        return "Garage "+str(self.name)+": "+str(self.__cars)+" cars, "+d
    def __door_ok(self):
        if self.__open:
            return True
        else:
            return False
    def __space_ok(self,n):
        if self.__cars+n>6 or self.__cars+n<0:
            return False
        else:
            return True
    def __cars_ok(self,n):
        if self.__cars-n<0:
            return False
        else:
            return True
    def __ready_in(self,n):
        if self.__door_ok() and self.__space_ok(n):
            return True
        else:
            return False
    def can_enter(self,n):
        return self.__ready_in(n)
    def enter(self,n):
        if n<=0:
            print("Invalid number.")
            return
        if self.__door_ok()==False:
            print("Door closed.")
            return
        if self.__space_ok(n)==False:
            print("Garage full.")
            return
        self.__cars+=n
        self.__moves+=1
        print("In: "+str(n)+" car(s).")
    def leave(self,n):
        if n<=0:
            print("Invalid number.")
            return
        if self.__door_ok()==False:
            print("Door closed.")
            return
        if self.__cars_ok(n)==False:
            print("Not enough cars.")
            return
        self.__cars-=n
        self.__moves+=1
        print("Out: "+str(n)+" car(s).")

if __name__=="__main__":
    g=Garage(" G1 ",2)
    print(g)
    print(g.is_open())
    print(g.get_cars())
    print(g.get_moves())
    g.close_door()
    g.open_door()
    g.open_door()
    print(g)
    
    print(g.can_enter(1))
    print(g.can_enter(5))
    g.enter(1)
    print(g.get_cars())
    print(g.get_moves())
    g.enter(4)
    g.enter(0)
    g.leave(10)
    g.leave(2)
    print(g.get_cars())
    g.leave(2)
    g.close_door()
    g.enter(1)
    g.open_door()
    g.open_door()
    print(g.get_moves())
    print(g)