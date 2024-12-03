import logging
import os
import networkx as nx
import pandas as pd
import csv
import json
from generateGraphs import GraphManager
from dominationSetCalculation import DominationSetCalc

class GraphInterpreter:
    def __init__(self, input_dir="largeGraphs", output_dir="output/interpreted"):
        self.input_dir = input_dir
        self.output_dir = output_dir

    def load_graph(self, input_subdir, filename):
        """
        Load the graph using the appropriate method and return the load graph.
        """
        if "snap" in input_subdir.lower():
            if filename.endswith(".txt"):
                return self.from_txt(input_subdir, filename)
            elif filename.endswith(".csv"):
                return self.from_csv(input_subdir, filename)
            else:
                raise ValueError(f"Format not supported for snap: {filename}")
        elif "sedgewick" in input_subdir.lower():
            return self.from_sedgewick(input_subdir, filename)
        else:
            raise ValueError(f"Subfolder not recognized: {input_subdir}")

    def from_txt(self, input_subdir, filename):
        """
        Read a graph from a .txt file where each row is a pair of vertices represented by an edge.
        """
        input_path = os.path.join(self.input_dir, input_subdir, filename)
        G = nx.Graph()
        with open(input_path, 'r') as file:
            for line in file:
                source, target = map(int, line.split())
                G.add_edge(source, target)
        return G

    def from_csv(self, input_subdir, filename):
        """
        Read a graph from a .csv where the two first columns represent the edges.
        """
        input_path = os.path.join(self.input_dir, input_subdir, filename)
        df = pd.read_csv(input_path)
        if len(df.columns) < 2:
            raise ValueError("csv must include, at least, two columns to define the edges.")
        edges = df.iloc[:, :2].values
        G = nx.Graph()
        G.add_edges_from(edges)
        return G

    def from_sedgewick(self, input_subdir, filename):
        """
        Read a graph in Sedgewick & Wayne format.
        """
        input_path = os.path.join(self.input_dir, input_subdir, filename)
        G = nx.Graph()
        with open(input_path, 'r') as f:
            for _ in range(4):
                next(f)
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 2:
                    v1, v2 = map(int, parts[:2])
                    if v1 != v2:
                        G.add_edge(v1, v2)
        return G
    
if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

    interpreter = GraphInterpreter(input_dir="largeGraphs", output_dir="output/interpreted")
    dominationCalc = DominationSetCalc()

    logging.info("Loading Twitch graph...")
    G_twitch = interpreter.from_csv(input_subdir="twitch/PTBR", filename="musae_PTBR_edges.csv")
    # logging.info(f"Graph loaded: {nx.info(G_twitch)}")

    nodes = set(G_twitch.nodes())
    k_probs = [0.1, 0.25, 0.5, 0.75]

    pos = nx.spring_layout(G_twitch, seed=42)

    all_results = {}

    for k_prob in k_probs:
        k = round(len(nodes) * k_prob)
        logging.info(f"Testing for k = {k} ({k_prob * 100:.0f}% of nodes)")

        results = {}

        # Algorithm 1
        results["R1"] = dominationCalc.randomizedAlgorithm1(G_twitch, nodes, k)
        logging.info(f"Algorithm R1: Solution - {results['R1'][0]}, Basic Operations - {results['R1'][2]}, Solutions Tested - {results['R1'][3]}")

        # Algorithm 2
        results["R2"] = dominationCalc.randomizedAlgorithm2(G_twitch, nodes, k)
        logging.info(f"Algorithm R2: Solution - {results['R2'][0]}, Basic Operations - {results['R2'][2]}, Solutions Tested - {results['R2'][3]}")

        # Algorithm 3
        results["R3"] = dominationCalc.randomizedAlgorithm3(G_twitch, nodes, k)
        logging.info(f"Algorithm R3: Solution - {results['R3'][0]}, Basic Operations - {results['R3'][2]}, Solutions Tested - {results['R3'][3]}")

        # Algorithm 4
        results["R4"] = dominationCalc.randomizedAlgorithm4(G_twitch, nodes, k)
        logging.info(f"Algorithm R4: Solution - {results['R4'][1]}, Basic Operations - {results['R4'][3]}, Solutions Tested - {results['R4'][4]}")

        # Algorithm 5
        results["R5"] = dominationCalc.randomizedAlgorithm5(G_twitch, nodes, k)
        logging.info(f"Algorithm R5: Solution - {results['R5'][1]}, Basic Operations - {results['R5'][3]}, Solutions Tested - {results['R5'][4]}")

        all_results[k_prob] = results

    logging.info("Algorithms concluded.")

    # testing another graph larger than the last one
    # logging.info("Loading Sedgewick large graph (SWlargeG.txt)...")
    # G_swlarge = interpreter.from_sedgewick(input_subdir="SW_ALGUNS_GRAFOS", filename="SWlargeG.txt")
    # nodes_swlarge = set(G_swlarge.nodes())

    # for k_prob in k_probs:
    #     k = round(len(nodes_swlarge) * k_prob)
    #     logging.info(f"Testing SWlargeG graph for k = {k} ({k_prob * 100:.0f}% of nodes)")

    #     results = {}

    #     # Algorithm 1
    #     results["R1"] = dominationCalc.randomizedAlgorithm1(G_swlarge, nodes_swlarge, k)
    #     logging.info(f"Algorithm R1: Solution - {results['R1'][0]}, Basic Operations - {results['R1'][2]}, Solutions Tested - {results['R1'][3]}")

    #     # Algorithm 2
    #     results["R2"] = dominationCalc.randomizedAlgorithm2(G_swlarge, nodes_swlarge, k)
    #     logging.info(f"Algorithm R2: Solution - {results['R2'][0]}, Basic Operations - {results['R2'][2]}, Solutions Tested - {results['R2'][3]}")

    #     # Algorithm 3
    #     results["R3"] = dominationCalc.randomizedAlgorithm3(G_swlarge, nodes_swlarge, k)
    #     logging.info(f"Algorithm R3: Solution - {results['R3'][0]}, Basic Operations - {results['R3'][2]}, Solutions Tested - {results['R3'][3]}")

    #     # Algorithm 4
    #     results["R4"] = dominationCalc.randomizedAlgorithm4(G_swlarge, nodes_swlarge, k)
    #     logging.info(f"Algorithm R4: Solution - {results['R4'][1]}, Basic Operations - {results['R4'][3]}, Solutions Tested - {results['R4'][4]}")

    #     # Algorithm 5
    #     results["R5"] = dominationCalc.randomizedAlgorithm5(G_swlarge, nodes_swlarge, k)
    #     logging.info(f"Algorithm R5: Solution - {results['R5'][1]}, Basic Operations - {results['R5'][3]}, Solutions Tested - {results['R5'][4]}")

    #     all_results[f"SWlarge_{k_prob}"] = results

    # logging.info("Algorithms concluded.")