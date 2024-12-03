import os
import logging
import random
import time
import csv
import json
import networkx as nx
from generateGraphs import GraphManager
from dominationSetCalculation import DominationSetCalc

class Main:
    def __init__(self, graph_manager, show_graph=False):
        self.graph_manager = graph_manager
        self.show_graph = show_graph

    def run(self, numNodes, edgesProbability, kProb, strategy=None):
        G = self.graph_manager.load_graph(numNodes, edgesProbability)
        
        if G is None:
            G = self.graph_manager.generate(numNodes, edgesProbability)
        
        if self.show_graph:
            self.graph_manager.show_graph(G)
        
        dominationCalc = DominationSetCalc()
        
        nodes = set(G.nodes()) # list the nodes of the graph G
        k = round(len(nodes)*kProb)

        if strategy == 'greedy':
            startGH = time.time() # calculate execution time  
            binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH = dominationCalc.greedyHeuristic(G, nodes, k)
            endGH = time.time() - startGH

            return {
                'k': k,
                'binaryGH': binaryGH,
                'solutionGH': solutionGH,
                'basicOperationsGH': basicOperationsGH,
                'solutionsTestedGH': solutionsTestedGH,
                'endGH': endGH
            }
        
        elif strategy == 'random1':
            startR1 = time.time() # calculate execution time  
            binaryR1, solutionR1, basicOperationsR1, solutionsTestedR1 = dominationCalc.randomizedAlgorithm1(G, nodes, k)
            endR1 = time.time() - startR1

            return {
                'k': k,
                'binaryR1': binaryR1,
                'solutionR1': solutionR1,
                'basicOperationsR1': basicOperationsR1,
                'solutionsTestedR1': solutionsTestedR1,
                'endR1': endR1
            }
        
        elif strategy == 'random2':
            startR2 = time.time() # calculate execution time  
            binaryR2, solutionR2, basicOperationsR2, solutionsTestedR2 = dominationCalc.randomizedAlgorithm2(G, nodes, k)
            endR2 = time.time() - startR2

            return {
                'k': k,
                'binaryR2': binaryR2,
                'solutionR2': solutionR2,
                'basicOperationsR2': basicOperationsR2,
                'solutionsTestedR2': solutionsTestedR2,
                'endR2': endR2
            }
        
        elif strategy == 'random3':
            binaryR3, solutionR3, basicOperationsR3, solutionsTestedR3, endR3 = dominationCalc.randomizedAlgorithm3(G, nodes, k)

            return {
                'k': k,
                'binaryR3': binaryR3,
                'solutionR3': solutionR3,
                'basicOperationsR3': basicOperationsR3,
                'solutionsTestedR3': solutionsTestedR3,
                'endR3': endR3
            }

        elif strategy == 'random4':
            startR4 = time.time() # calculate execution time  
            alpha, binaryR4, solutionR4, basicOperationsR4, solutionsTestedR4 = dominationCalc.randomizedAlgorithm4(G, nodes, k)
            endR4 = time.time() - startR4

            return {
                'k': k,
                'alpha': alpha,
                'binaryR4': binaryR4,
                'solutionR4': solutionR4,
                'basicOperationsR4': basicOperationsR4,
                'solutionsTestedR4': solutionsTestedR4,
                'endR4': endR4
            }
        
        elif strategy == 'random5':
            startR5 = time.time() # calculate execution time  
            alpha, binaryR5, solutionR5, basicOperationsR5, solutionsTestedR5 = dominationCalc.randomizedAlgorithm5(G, nodes, k)
            endR5 = time.time() - startR5

            return {
                'k': k,
                'alpha': alpha,
                'binaryR5': binaryR5,
                'solutionR5': solutionR5,
                'basicOperationsR5': basicOperationsR5,
                'solutionsTestedR5': solutionsTestedR5,
                'endR5': endR5
            }
            
        else:

            startES = time.time() # calculate execution time ES
            binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES = dominationCalc.exhaustiveSearch(G, k)
            endES = time.time() - startES

            startGH = time.time() # calculate execution time GH
            binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH = dominationCalc.greedyHeuristic(G, nodes, k)
            endGH = time.time() - startGH

            startR1 = time.time() # calculate execution time R1
            binaryR1, solutionR1, basicOperationsR1, solutionsTestedR1 = dominationCalc.randomizedAlgorithm1(G, nodes, k)
            endR1 = time.time() - startR1

            startR2 = time.time() # calculate execution time R2
            binaryR2, solutionR2, basicOperationsR2, solutionsTestedR2 = dominationCalc.randomizedAlgorithm2(G, nodes, k)
            endR2 = time.time() - startR2

            binaryR3, solutionR3, basicOperationsR3, solutionsTestedR3, endR3 = dominationCalc.randomizedAlgorithm3(G, nodes, k)

            startR4 = time.time() # calculate execution time  
            alpha4, binaryR4, solutionR4, basicOperationsR4, solutionsTestedR4 = dominationCalc.randomizedAlgorithm4(G, nodes, k)
            endR4 = time.time() - startR4

            startR5 = time.time() # calculate execution time  
            alpha5, binaryR5, solutionR5, basicOperationsR5, solutionsTestedR5 = dominationCalc.randomizedAlgorithm5(G, nodes, k)
            endR5 = time.time() - startR5

            return {
                'k': k,
                'binaryES': binaryES,
                'solutionES': solutionES,
                'basicOperationsES': basicOperationsES,
                'solutionsTestedES': solutionsTestedES,
                'solutionsFoundES': solutionsFoundES,
                'endES': endES,
                'binaryGH': binaryGH,
                'solutionGH': solutionGH,
                'basicOperationsGH': basicOperationsGH,
                'solutionsTestedGH': solutionsTestedGH,
                'endGH': endGH,
                'binaryR1': binaryR1,
                'solutionR1': solutionR1,
                'basicOperationsR1': basicOperationsR1,
                'solutionsTestedR1': solutionsTestedR1,
                'endR1': endR1,
                'binaryR2': binaryR2,
                'solutionR2': solutionR2,
                'basicOperationsR2': basicOperationsR2,
                'solutionsTestedR2': solutionsTestedR2,
                'endR2': endR2,
                'binaryR3': binaryR3,
                'solutionR3': solutionR3,
                'basicOperationsR3': basicOperationsR3,
                'solutionsTestedR3': solutionsTestedR3,
                'endR3': endR3,
                'alpha4': alpha4,
                'binaryR4': binaryR4,
                'solutionR4': solutionR4,
                'basicOperationsR4': basicOperationsR4,
                'solutionsTestedR4': solutionsTestedR4,
                'endR4': endR4,
                'alpha5': alpha5,
                'binaryR5': binaryR5,
                'solutionR5': solutionR5,
                'basicOperationsR5': basicOperationsR5,
                'solutionsTestedR5': solutionsTestedR5,
                'endR5': endR5
            }
        
    def storePrintResults(self, numNodesES, numNodesGH, edgesProbability, kProbability):

        graph_manager = GraphManager()

        correctAnswersGH = 0 # caluclate the number of greddy heuristic correct answers
        correctAnswersR1 = 0 # caluclate the number of randomized algorithm 1 correct answers
        correctAnswersR2 = 0 # caluclate the number of randomized algorithm 2 correct answers
        correctAnswersR3 = 0 # caluclate the number of randomized algorithm 3 correct answers
        correctAnswersR4 = 0 # caluclate the number of randomized algorithm 4 correct answers
        correctAnswersR5 = 0 # caluclate the number of randomized algorithm 5 correct answers
        totalNumberTests = 0 # total number of instances tested with different numbers of nodes and probabilities from the number of edges and size k

        resultsES = []
        resultsGH = []
        resultsR1 = []
        resultsR2 = []
        resultsR3 = []
        resultsR4 = []
        resultsR5 = []

        print("Decision problem: does G have a dominating set with k vertices?\n")
        print("all results in tables - EXPERIMENTAL ANALYSIS")

        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution ES':<15}{'Number of basic operations ES':<35}{'Number of solutions tested ES':<32}{'Number of solutions found ES':<32}{'Execution time ES':<20}")
        for i in range(len(numNodesES)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesES[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb)
                    
                    # check correct answers of the greedy heuristic
                    if resultsRun['binaryGH'] == resultsRun['binaryES']:
                        correctAnswersGH += 1

                    # check correct answers of the first randomized algorithm
                    if resultsRun['binaryR1'] == resultsRun['binaryES']:
                        correctAnswersR1 += 1

                    # check correct answers of the second randomized algorithm
                    if resultsRun['binaryR2'] == resultsRun['binaryES']:
                        correctAnswersR2 += 1

                    # check correct answers of the third randomized algorithm
                    if resultsRun['binaryR3'] == resultsRun['binaryES']:
                        correctAnswersR3 += 1

                    # check correct answers of the fourth randomized algorithm
                    if resultsRun['binaryR4'] == resultsRun['binaryES']:
                        correctAnswersR4 += 1

                    # check correct answers of the fifth randomized algorithm
                    if resultsRun['binaryR5'] == resultsRun['binaryES']:
                        correctAnswersR5 += 1

                    totalNumberTests += 1

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryES']:<15}{resultsRun['basicOperationsES']:<35}{resultsRun['solutionsTestedES']:<32}{resultsRun['solutionsFoundES']:<32}{resultsRun['endES']:<20}")
                
                    resultES = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['binaryES'],
                        resultsRun['basicOperationsES'],
                        resultsRun['solutionsTestedES'],
                        resultsRun['solutionsFoundES'],
                        resultsRun['endES']
                    ]

                    resultsES.append(resultES)

                    if resultsRun['binaryES'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kES.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsES', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(resultsRun['solutionES'], f)


        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution GH':<15}{'Number of basic operations GH':<35}{'Number of solutions tested GH':<32}{'Execution time GH':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'greedy')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryGH']:<15}{resultsRun['basicOperationsGH']:<35}{resultsRun['solutionsTestedGH']:<32}{resultsRun['endGH']:<20}")
                
                    resultGH = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['binaryGH'],
                        resultsRun['basicOperationsGH'],
                        resultsRun['solutionsTestedGH'],
                        resultsRun['endGH']
                    ]

                    resultsGH.append(resultGH)

                    if resultsRun['binaryGH'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kGH.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsGH', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionGH']), f)


        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution R1':<15}{'Number of basic operations R1':<35}{'Number of solutions tested R1':<32}{'Execution time R1':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'random1')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryR1']:<15}{resultsRun['basicOperationsR1']:<35}{resultsRun['solutionsTestedR1']:<32}{resultsRun['endR1']:<20}")
                
                    resultR1 = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['binaryR1'],
                        resultsRun['basicOperationsR1'],
                        resultsRun['solutionsTestedR1'],
                        resultsRun['endR1']
                    ]

                    resultsR1.append(resultR1)

                    if resultsRun['binaryR1'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kR1.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsR1', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionR1']), f)

        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution R2':<15}{'Number of basic operations R2':<35}{'Number of solutions tested R2':<32}{'Execution time R2':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'random2')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryR2']:<15}{resultsRun['basicOperationsR2']:<35}{resultsRun['solutionsTestedR2']:<32}{resultsRun['endR2']:<20}")
                
                    resultR2 = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['binaryR2'],
                        resultsRun['basicOperationsR2'],
                        resultsRun['solutionsTestedR2'],
                        resultsRun['endR2']
                    ]

                    resultsR2.append(resultR2)

                    if resultsRun['binaryR2'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kR2.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsR2', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionR2']), f)

        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution R3':<15}{'Number of basic operations R3':<35}{'Number of solutions tested R3':<32}{'Execution time R3':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'random3')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryR3']:<15}{resultsRun['basicOperationsR3']:<35}{resultsRun['solutionsTestedR3']:<32}{resultsRun['endR3']:<20}")
                
                    resultR3 = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['binaryR3'],
                        resultsRun['basicOperationsR3'],
                        resultsRun['solutionsTestedR3'],
                        resultsRun['endR3']
                    ]

                    resultsR3.append(resultR3)

                    if resultsRun['binaryR3'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kR3.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsR3', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionR3']), f)

        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'alpha':<7}{'Solution R4':<15}{'Number of basic operations R4':<35}{'Number of solutions tested R4':<32}{'Execution time R4':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'random4')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['alpha']:<7}{resultsRun['binaryR4']:<15}{resultsRun['basicOperationsR4']:<35}{resultsRun['solutionsTestedR4']:<32}{resultsRun['endR4']:<20}")
                
                    resultR4 = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['alpha'],
                        resultsRun['binaryR4'],
                        resultsRun['basicOperationsR4'],
                        resultsRun['solutionsTestedR4'],
                        resultsRun['endR4']
                    ]

                    resultsR4.append(resultR4)

                    if resultsRun['binaryR4'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}k{resultsRun['alpha']}alphaR4.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsR4', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionR4']), f)
        
        print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'alpha':<7}{'Solution R5':<15}{'Number of basic operations R5':<35}{'Number of solutions tested R5':<32}{'Execution time R5':<20}")
        for i in range(len(numNodesGH)):
            for j in range(len(edgesProbability)):
                for n in range(len(kProbability)):
                    mainProgram = Main(graph_manager, show_graph)

                    nodes = numNodesGH[i]
                    edgeProb = edgesProbability[j]
                    kProb = kProbability[n]

                    resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'random5')

                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['alpha']:<7}{resultsRun['binaryR5']:<15}{resultsRun['basicOperationsR5']:<35}{resultsRun['solutionsTestedR5']:<32}{resultsRun['endR5']:<20}")
                
                    resultR5 = [
                        nodes,
                        edgeProb,
                        kProb,
                        resultsRun['k'],
                        resultsRun['alpha'],
                        resultsRun['binaryR5'],
                        resultsRun['basicOperationsR5'],
                        resultsRun['solutionsTestedR5'],
                        resultsRun['endR5']
                    ]

                    resultsR5.append(resultR5)

                    if resultsRun['binaryR5'] == 1:
                        filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}k{resultsRun['alpha']}alphaR5.json'
                        jsonFilepath = os.path.join('json', 'jsonSolutionsR5', filename)
                        with open(jsonFilepath, 'w') as f:
                            json.dump(list(resultsRun['solutionR5']), f)


        # store results in csv files
        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisES.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution ES', 'Number of basic operations ES', 'Number of solutions tested ES', 'Number of solutions found ES', 'Execution time ES'])
            writer.writerows(resultsES)

        print("\nResults stored in dominatingSetExperimentalAnalysisES.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisGH.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution GH', 'Number of basic operations GH', 'Number of solutions tested GH', 'Execution time GH'])
            writer.writerows(resultsGH)

        print("\nResults stored in dominatingSetExperimentalAnalysisGH.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisR1.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution R1', 'Number of basic operations R1', 'Number of solutions tested R1', 'Execution time R1'])
            writer.writerows(resultsR1)

        print("\nResults stored in dominatingSetExperimentalAnalysisR1.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisR2.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution R2', 'Number of basic operations R2', 'Number of solutions tested R2', 'Execution time R2'])
            writer.writerows(resultsR2)

        print("\nResults stored in dominatingSetExperimentalAnalysisR2.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisR3.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution R3', 'Number of basic operations R3', 'Number of solutions tested R3', 'Execution time R3'])
            writer.writerows(resultsR3)

        print("\nResults stored in dominatingSetExperimentalAnalysisR3.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisR4.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'alpha', 'Solution R4', 'Number of basic operations R4', 'Number of solutions tested R4', 'Execution time R4'])
            writer.writerows(resultsR4)

        print("\nResults stored in dominatingSetExperimentalAnalysisR4.csv")

        csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisR5.csv')
        with open(csvFilepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'alpha', 'Solution R5', 'Number of basic operations R5', 'Number of solutions tested R5', 'Execution time R5'])
            writer.writerows(resultsR5)

        print("\nResults stored in dominatingSetExperimentalAnalysisR5.csv")

        # precision formula: number of correct answers / total number of instances tested >> calculated after many tries

        # calculation of the precision of the greedy heuristic
        precisionGH = correctAnswersGH/totalNumberTests
        print("\nPrecision of the Greedy Heuristic:", precisionGH*100, "%")

        # calculation of the precision of the first randomized algorithm
        precisionR1 = correctAnswersR1/totalNumberTests
        print("\nAccuracy of the First Randomized Algorithm:", precisionR1*100, "%")

        # calculation of the precision of the second randomized algorithm
        precisionR2 = correctAnswersR2/totalNumberTests
        print("\nAccuracy of the Second Randomized Algorithm:", precisionR2*100, "%")

        # calculation of the precision of the third randomized algorithm
        precisionR3 = correctAnswersR3/totalNumberTests
        print("\nAccuracy of the Third Randomized Algorithm:", precisionR3*100, "%")

        # calculation of the precision of the fourth randomized algorithm
        precisionR4 = correctAnswersR4/totalNumberTests
        print("\nAccuracy of the Fourth Randomized Algorithm:", precisionR4*100, "%")

        # calculation of the precision of the fifth randomized algorithm
        precisionR5 = correctAnswersR5/totalNumberTests
        print("\nAccuracy of the Fifth Randomized Algorithm:", precisionR5*100, "%")

        return precisionGH, precisionR1, precisionR2, precisionR3, precisionR4, precisionR5

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

    graph_manager = GraphManager()
    numNodesES = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27)
    numNodesGH = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27, 30, 40, 50, 75, 85, 100, 200, 400)
    edgesProbability = [0.125, 0.25, 0.5, 0.75] # max number of edges has probability 1
    kProbability = [0.125, 0.25, 0.5, 0.75]
    show_graph = False # no need when we have a automatized main because we need to close the plot show so the program can continue
    runs = 5

    precisions = {
        'greedy': [],
        'random1': [],
        'random2': [],
        'random3': [],
        'random4': [],
        'random5': []
    }

    for _ in range(runs):

        random.seed(107658) # seed for reproducibility with student number

        mainProgram = Main(graph_manager)
        
        # call storePrintResults here
        precisionGH, precisionR1, precisionR2, precisionR3, precisionR4, precisionR5 = mainProgram.storePrintResults(numNodesES, numNodesGH, edgesProbability, kProbability)
        
        precisions['greedy'].append(precisionGH)
        precisions['random1'].append(precisionR1)
        precisions['random2'].append(precisionR2)
        precisions['random3'].append(precisionR3)
        precisions['random4'].append(precisionR4)
        precisions['random5'].append(precisionR5)

    # calculate statistics
    for algorithm, precisions in precisions.items():
        avg_precision = sum(precisions) / len(precisions)
        min_precision = min(precisions)
        max_precision = max(precisions)

        print(f"\n{algorithm} Statistics:")
        print(f"Average Precision: {avg_precision:.2%}")
        print(f"Minimum Precision: {min_precision:.2%}")
        print(f"Maximum Precision: {max_precision:.2%}")