from abc import ABC, abstractmethod
from app.models.event import Event


class BaseCollector(ABC):
    @abstractmethod
    def collect(self) -> list[Event]:
        raise NotImplementedError