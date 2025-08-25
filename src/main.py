"""
Main integration - Quantum vs Classical routing
"""

from quantum_router import QuantumTrafficRouter
from traffic_simulator import TrafficNetwork
import time

def compare_routing_methods():
    # Setup
    network = TrafficNetwork(grid_size=5)
    quantum_router = QuantumTrafficRouter()
    
    # Add test vehicles
    network.add_vehicle((0, 0), (4, 4))
    network.add_vehicle((4, 0), (0, 4))
    
    # Classical routing
    start_time = time.time()
    classical_path1 = network.find_shortest_path((0, 0), (4, 4))
    classical_path2 = network.find_shortest_path((4, 0), (0, 4))
    classical_time = time.time() - start_time
    
    # Quantum routing (simplified for now)
    start_time = time.time()
    circuit, quantum_results = quantum_router.run_quantum_routing()
    quantum_time = time.time() - start_time
    
    print(f"Classical routing time: {classical_time:.4f}s")
    print(f"Classical paths: {classical_path1}, {classical_path2}")
    print(f"\nQuantum routing time: {quantum_time:.4f}s")
    print(f"Quantum results: {quantum_results}")
    
    # Visualize
    network.visualize_network()
    circuit.draw('mpl')

if __name__ == "__main__":
    compare_routing_methods()