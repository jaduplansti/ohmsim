from abc import abstractmethod, ABC 

"""Main Parent Class Of All Lessons
    Its Abstract duh.
"""

class Lesson(ABC):
    def __init__(self, lesson_view):
        self.lesson_view = lesson_view
        self.state = 0

    @abstractmethod
    def step(self):
        """To be implemented in other subclasses
        """
        pass 


