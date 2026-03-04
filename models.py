from dataclasses import dataclass
from typing import List

@dataclass
class Edge:
    from_node: str
    to_node: str
    capacity: int
    time: int = 0

@dataclass
class NetworkConfig:
    stations: List[str]
    sources: List[str]
    sinks: List[str]
    routes: List[Edge]
