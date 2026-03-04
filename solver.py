from collections import defaultdict, deque
from typing import List, Dict, Any
from models import Edge, NetworkConfig

class MaxFlowSolver:
    def __init__(self, config: NetworkConfig):
        self.config = config
        self.nodes = config.stations
        self.edges = config.routes
        self.sources = config.sources
        self.sinks = config.sinks
        
        self.graph = defaultdict(lambda: defaultdict(int))
        self.original_capacities = {}

        self.super_source = 'SUPER_SOURCE'
        self.super_sink = 'SUPER_SINK'

        self._build_graph()

    def _add_edge(self, u: str, v: str, capacity: int):
        self.graph[u][v] += capacity
        # Ensure reverse edge exists for residual graph
        if v not in self.graph or u not in self.graph[v]:
            self.graph[v][u] += 0

    def _build_graph(self):
        for edge in self.edges:
            self._add_edge(edge.from_node, edge.to_node, edge.capacity)
            self.original_capacities[(edge.from_node, edge.to_node)] = \
                self.original_capacities.get((edge.from_node, edge.to_node), 0) + edge.capacity

        for source in self.sources:
            self._add_edge(self.super_source, source, float('inf'))

        for sink in self.sinks:
            self._add_edge(sink, self.super_sink, float('inf'))

    def bfs(self, parent: Dict[str, str]) -> bool:
        visited = set()
        queue = deque([self.super_source])
        visited.add(self.super_source)

        while queue:
            u = queue.popleft()
            for v, capacity in self.graph[u].items():
                if v not in visited and capacity > 0:
                    queue.append(v)
                    visited.add(v)
                    parent[v] = u
                    if v == self.super_sink:
                        return True
        return False

    def solve(self) -> int:
        parent = {}
        max_flow = 0

        while self.bfs(parent):
            path_flow = float('inf')
            s = self.super_sink
            
            while s != self.super_source:
                path_flow = min(path_flow, self.graph[parent[s]][s])
                s = parent[s]

            max_flow += path_flow
            v = self.super_sink

            while v != self.super_source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]

        return max_flow

    def get_flow_per_route(self) -> List[Dict[str, Any]]:
        flow_results = []
        for edge in self.edges:
            u, v = edge.from_node, edge.to_node
            original_cap = self.original_capacities.get((u, v), 0)
            residual_cap = self.graph[u].get(v, 0)
            
            flow = original_cap - residual_cap
            
            flow_results.append({
                'from': u,
                'to': v,
                'flow': flow,
                'capacity': edge.capacity,
                'time': edge.time
            })
        return flow_results
