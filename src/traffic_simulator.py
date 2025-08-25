"""
Classical Traffic Simulation for Comparison
"""

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from typing import List, Tuple

class TrafficNetwork:
    def __init__(self, grid_size=5):
        self.grid_size = grid_size
        self.graph = nx.grid_2d_graph(grid_size, grid_size)
        self.vehicles = []
        
    def add_vehicle(self, start: Tuple[int, int], end: Tuple[int, int]):
        """Add a vehicle with start and end points"""
        vehicle = {
            'id': len(self.vehicles),
            'start': start,
            'end': end,
            'current': start,
            'path': []
        }
        self.vehicles.append(vehicle)
        return vehicle['id']
    
    def find_shortest_path(self, start, end):
        """Classical shortest path - for comparison with quantum"""
        return nx.shortest_path(self.graph, start, end)
    
    def visualize_network(self):
        """Visualize the traffic network"""
        pos = {(x, y): (x, y) for x, y in self.graph.nodes()}
        
        plt.figure(figsize=(8, 8))
        nx.draw(self.graph, pos, node_color='lightblue', 
                with_labels=True, node_size=500)
        
        # Draw vehicles
        for vehicle in self.vehicles:
            x, y = vehicle['current']
            plt.scatter(x, y, c='red', s=200, marker='o')
            
        plt.title("Traffic Network Grid")
        plt.show()

# Test it!
if __name__ == "__main__":
    network = TrafficNetwork(grid_size=5)
    network.add_vehicle((0, 0), (4, 4))
    network.add_vehicle((4, 0), (0, 4))
    network.visualize_network()