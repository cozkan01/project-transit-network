# Transit Network Simulation Tool

A Python CLI tool for simulating city public transit networks. It models stations as nodes and routes as edges with travel times and passenger capacities. The tool uses a max-flow algorithm to find the optimal routing plan that maximizes passenger throughput across the whole network.

## Project Structure

- `main.py`: Entry point for the application.
- `models.py`: Data models for stations, routes, and network configuration.
- `config_parser.py`: Parser for network configuration JSON files.
- `solver.py`: Max-flow solver implementation using Edmonds-Karp (BFS-based) algorithm.
- `config.json`: Sample network configuration.

## Usage

Run the tool with a configuration file:

```bash
python main.py config.json
```
