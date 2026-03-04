import sys
import os

from config_parser import ConfigParser
from solver import MaxFlowSolver

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <config.json>")
        sys.exit(1)

    config_path = sys.argv[1]
    
    print(f"Loading network configuration from {config_path}...")
    try:
        config = ConfigParser.parse(config_path)
    except FileNotFoundError:
        print(f"Error: Configuration file '{config_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing configuration: {e}")
        sys.exit(1)

    print(f"Loaded {len(config.stations)} stations and {len(config.routes)} routes.")
    print("Calculating optimal routing plan to maximize passenger throughput...\n")

    solver = MaxFlowSolver(config)
    total_flow = solver.solve()
    
    print("=" * 40)
    print(f"MAXIMUM NETWORK THROUGHPUT: {total_flow} passengers/time unit")
    print("=" * 40)
    print("\nOptimal Flow per Route:")
    
    flow_results = solver.get_flow_per_route()
    
    # Sort results for better readability (by 'from' then 'to' node)
    flow_results.sort(key=lambda x: (x['from'], x['to']))
    
    for route in flow_results:
        flow = route['flow']
        capacity = route['capacity']
        status = "SATURATED" if flow == capacity else "OK"
        print(f"  {route['from']:<10} -> {route['to']:<10} | Flow: {flow:>4}/{capacity:<4} | {status}")
        
    print("\nAnalysis complete.")

if __name__ == '__main__':
    main()
