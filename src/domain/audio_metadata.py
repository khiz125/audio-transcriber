
from abc import ABC, abstractmethod

class AudioMetadata(ABC):
    
    @abstractmethod
    def get_duration(self, path: str) -> float:
        pass
