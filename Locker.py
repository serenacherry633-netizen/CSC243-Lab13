class Locker :
    def __init__(self, name,pin):
        self.name  = name 
        self.__pin = pin 
        self.__closed = True 
        self.__wrong = 0
        def get_wrong(self):
            return self.__wrong 
        def is_closed (self):
            return self.closed
            
