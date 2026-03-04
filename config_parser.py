import json
from models import Edge, NetworkConfig

class ConfigParser:
    @staticmethod
    def parse(file_path: str) -> NetworkConfig:
        with open(file_path, 'r') as f:
            data = json.load(f)

        routes = [
            Edge(
                from_node=r['from'],
                to_node=r['to'],
                capacity=r['capacity'],
                time=r.get('time', 0)
            ) for r in data.get('routes', [])
        ]

        return NetworkConfig(
            stations=data.get('stations', []),
            sources=data.get('sources', []),
            sinks=data.get('sinks', []),
            routes=routes
        )
