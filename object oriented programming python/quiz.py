class QuizSession:
    def __init__(self, max_point=100):
        self.__score=0
        self.__max_possible = max_point
    @property           #getter to show the value
    def score(self):
        percentage=(self.__score*100)/self.__max_possible
        print(f"your percentage is {percentage}")
        
    @score.setter           #setter change the val
    def score(self,value):
        self.__score=value
         
#     def restart(self):
#         pass
session=QuizSession(100)
session.score=89
x=session.score
print(x)


    
    
        