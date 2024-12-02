import logging
import math
import time
import random
from random import seed, shuffle, sample
import numpy as np
import networkx as nx
from matplotlib import colors as mcolors
import itertools as it

class DominationSetCalc:
    """
	This class finds if there is a domination set of a given Graph object with size k,
    with k = 12.5%, 25%, 50% and 75% of the number of the graph vertices.
	"""

    def __init__(self):
        # nodes = list(G.nodes())
        # edges = list(G.edges())
        ...

    def getAdjacencyMatrix(self, G): # first project
        """
		Gets the adjacency matrix of a graph G.
		"""

        basicOperations = 1 # get the adjacency matrix
        adjMatrix = nx.to_numpy_array(G, dtype = int)

        return adjMatrix, basicOperations

    def getSolution(self, G, k): # first project
        """
        Verifies if a graph G has a domination set with size k.
		Gets all the solutions of size k of the nodes in graph G
        that are domination sets of size k.
		"""
        
        basicOperations = 0
        solutionsTested = 0
        solutions = []
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        combinations, basicOperationsCombinations = self.generateCombinations(0, [], nodes, k)
        basicOperations += basicOperationsCombinations # count basic operations of getting all possible sombinations of size k

        for combination in  combinations:
            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
            basicOperations += basicOperationsDomination # count basic operations of check set domination
            solutionsTested += 1

            if dominantState:
                solutions.append(combination)

        if solutions != []:
            return 1, solutions, len(solutions), basicOperations, solutionsTested
        else:
            return 0, '-', 0, basicOperations, solutionsTested
    
    def verifyDomination(self, adjMatrix, combination): # first project
        """
		Verifies the domination of each given combination using the adjacency matrix.
        A domination set D dominates a graph when, all vertices not in that set D, are adjacent
        of, at least, one of the vertices in the domination set D.
        A node dominates itself and its adjacent nodes.
		"""        
        # S = G - combination, S is the set that stores all the nodes of G that are not in the possible domination set

        basicOperations = 0

        for i in range(len(adjMatrix)): # len(adjMatrix) is the total number of nodes graph G has
            if i not in combination:
                adjacentDominant = False
                basicOperations += 1

                for j in combination: # for each node in possible domination set
                    basicOperations += 1
                    if adjMatrix[i][j] == 1:
                        adjacentDominant = True
                        break # dont need to be adjacent to another one, one is good

                if not adjacentDominant:
                    basicOperations += 1
                    return False, basicOperations # set is not a domination set
        
        return True, basicOperations

    def generateCombinations(self, start, combination, nodes, k, combinations=None): # first project
        """
		Gets all the possible combinations of size k of the nodes
        in graph G, using a recurrence approach
		"""

        basicOperations = 0
        
        if combinations is None:
            combinations = []

        if len(combination) == k:
            combinations.append(combination)
            basicOperations += 1
            return
        
        
        for i in range(start, len(nodes)):
            basicOperations += 1
            self.generateCombinations(i + 1, combination + [nodes[i]], nodes, k, combinations)

        return combinations, basicOperations

    def calculateNodesDegree(self, adjMatrix): # first project
        """
		Calculates the degree of the nodes of graph G.
        The degree of a node is the number of nodes to which it is adjacent.
		"""
        
        basicOperations = 0
        degrees = {}


        for node, row in enumerate(adjMatrix):
            degrees[node] = int(sum(row))
            basicOperations += 1 + len(row) # add basic operations for each element in row

        return degrees, basicOperations
    
    def adjustDomination(self, nodes, adjMatrix, combination): # first project
        """
		In the case of the greedy heuristic, if it doesn't find any solution for a domination set of size k,
        we give it one more chance of finding it.
        Removes the last node of the given combination (in theory, it has a lower degree) and try another one.
        The new node is tested, for all nodes of undominated nodes we choose the one
        that has more coverage over the others in the set of undominated nodes.
        Coverage means that a node is adjacent to more nodes than the others.
		"""
        
        basicOperations = 0
        combination = list(combination)[:-1] # remove last element of possible domination set using list slicing
        basicOperations += 1 # operation of removing the last node

        dominatedNodes = set()
        for node in combination:            
            dominatedNodes.update({i for i, val in enumerate(adjMatrix[node]) if val == 1}) # store adj nodes of each node in combination set
            basicOperations += 1 + len(adjMatrix[node])
            
        undominatedNodes = nodes - dominatedNodes

        coverageUndominatedNodes = {node: 0 for node in undominatedNodes}
        basicOperations += len(undominatedNodes)
        
        for node in undominatedNodes:
            for i in undominatedNodes:
                if i != node and adjMatrix[node][i] == 1: # new node dominate i > +1 basic operation
                        coverageUndominatedNodes[node] += 1 # > +1 basic operation
                        basicOperations += 2 # 1 for verification and the other one for the increment

        combination.append(max(coverageUndominatedNodes, key=coverageUndominatedNodes.get)) # add the new node with higher domination coverage
        basicOperations += 1

        return combination, basicOperations

    # exhaustive search algorithm - first project
    def exhaustiveSearch(self, G, k):
        """
		Executes an exhaustive search to check if there is a domination
        set of size k for a given graph G with n nodes.
        Creates and verify all possible combinations of nodes that have size k.
		"""
        
        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        solutionsFound = 0
        
        # logging.info(f'graph G with {len(nodes)} nodes has k = {k} with {edgesProb*100}% of the total number of vertices')

        binary, solution, solutionsFound, basicOperationsCombinations, solutionsTestedCombinations = self.getSolution(G, k)
        basicOperations += basicOperationsCombinations
        solutionsTested += solutionsTestedCombinations

        return binary, solution, basicOperations, solutionsTested, solutionsFound

    # greedy heuristic - first project
    def greedyHeuristic(self, G, nodes, k):
        """
		Apply a greedy heuristic to check if there is a domination
        set of size k for a given graph G with n nodes.
        Greddy Heuristic:
            1. Evaluate the vertex degrees.
            2. Pick the vertex with higher degree until the set D reaches the size k.
            3. Verify if the set D is a domination set of G.
                - If YES, we have found a solution.
                - If NOT, we give it one more chance using the function adjustDomination.
            - In this adjustment, we might need to use the adjacency matrix to choose not only
            the higher degree vertex but one that covers the last adjacent vertices so D becomes a domination set.
		"""

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations
        solutionsTested = 0
        
        combination = set() # possible domination set

        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)
        basicOperations += basicOperationsMatrix

        degrees, basicOperationsDegrees = self.calculateNodesDegree(adjMatrix)
        basicOperations += basicOperationsDegrees

        sortedDegrees = sorted(degrees.items(), key=lambda item: item[1], reverse=True)

        for node, degree in sortedDegrees:
            if len(combination) < k:
                combination.add(node)
                basicOperations +=1

            else:
                break
        
        dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
        basicOperations += basicOperationsDomination # count basic operations of check set domination
        solutionsTested += 1

        if dominantState:
                solution = 1, combination, basicOperations, solutionsTested
        else:
            newCombination, basicOperationsAdjust = self.adjustDomination(nodes, adjMatrix, combination)
            basicOperations += basicOperationsAdjust
            
            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, newCombination)
            basicOperations += basicOperationsDomination
            solutionsTested += 1
            
            if dominantState:
                solution = 1, newCombination, basicOperations, solutionsTested
            else:
                solution = 0, '-', basicOperations, solutionsTested
        
        return solution
    
    # Second Project

    def generateRandomCombination(self, nodes, k): # first project
        """
		Gets a random combinations of size k of the nodes
        in graph G, using a recurrence approach
		"""

        basicOperations = 0

        random.seed(time.time())
        combination = random.sample(nodes, k)
        basicOperations += 1

        return combination, basicOperations

    def randomizedAlgorithm1(self, G, nodes, k):
        """
        Apply a randomized algorithm to check if there is a domination
        set of size k for a given graph G with n nodes.
        Create and verify a random combination of nodes that have size k.
        """

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        combination, basicOperationsCombinations = self.generateRandomCombination(nodes, k)
        basicOperations += basicOperationsCombinations # count basic operations of getting all possible sombinations of size k

        dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
        basicOperations += basicOperationsDomination # count basic operations of check set domination
        solutionsTested += 1

        if dominantState:
            return 1, combination, basicOperations, solutionsTested
        else:
            return 0, '-', basicOperations, solutionsTested

    def randomizedAlgorithm2(self, G, nodes, k):
        """
        Apply a randomized algorithm to check if there is a domination
        set of size k for a given graph G with n nodes.
        Create and verify random combinations of nodes that have size k, with 7 tries
        so the probability of finding a solution is higher.
        """

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        testedCombinations = set() # combinations already tested

        for i in range(7): # 7 tries instead of only one, higher probability of finding a solution
            combination, basicOperationsCombinations = self.generateRandomCombination(nodes, k)
            basicOperations += basicOperationsCombinations # count basic operations of getting all possible sombinations of size k

            if tuple(combination) in testedCombinations: # ensure that the solution was not tested yet
                basicOperations += 1
                continue

            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
            basicOperations += basicOperationsDomination # count basic operations of check set domination
            solutionsTested += 1

            if dominantState:
                return 1, combination, basicOperations, solutionsTested
            
            testedCombinations.add(tuple(combination))
            
        return 0, '-', basicOperations, solutionsTested
    
    def randomizedAlgorithm3(self, G, nodes, k):
        """
        Apply a randomized algorithm to check if there is a domination
        set of size k for a given graph G with n nodes.
        Create and verify random combinations of nodes that have size k, so the probability of finding a solution is higher.
        If it does not find a solution in the first attempts, it only stops after reaching
        25 combinations or the execution time reaches 10.
        """

        # calculate execution time
        start = time.time()

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        testedCombinations = set() # combinations already tested

        for i in range(20):
            maxTime = time.time() - start

            if maxTime > 10:
                return 0, '-', basicOperations, solutionsTested, maxTime

            combination, basicOperationsCombinations = self.generateRandomCombination(nodes, k)
            basicOperations += basicOperationsCombinations # count basic operations of getting all possible sombinations of size k

            if tuple(combination) in testedCombinations: # ensure that the solution was not tested yet
                basicOperations += 1
                continue

            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
            basicOperations += basicOperationsDomination # count basic operations of check set domination
            solutionsTested += 1

            if dominantState:
                end = time.time() - start
                return 1, combination, basicOperations, solutionsTested, end
            
            testedCombinations.add(tuple(combination))

        end = time.time() - start    
        return 0, '-', basicOperations, solutionsTested, end
    

    def randomizedAlgorithm4(self, G, nodes, k):
        """
        Apply a randomized algorithm to check if there is a domination
        set of size k for a given graph G with n nodes.
        Create and verify a random combinations of nodes that have size k.
        This approach combines a degree of randomness with some appropriate heuristics.
        A part of the set will be created as a random sample and the rest of it will be
        formed by applying a heuristic. The diferent proportions between these two methods
        will have in count a value of an alpha that will be the probability of the sample that is random,
        and consequently, the inverse of this probability is the part of the sample that is created with the heuristic.
        The heuristic applied is to choose the nodes with the highest coverage within the undominated nodes,
        if they are all already dominated and the combination is not yet of size k, it is accepted that a solution has been found,
        and other nodes in the graph that are not yet in the combination are searched for until size k is completed.
        """

        # calculate execution time
        start = time.time()

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        alpha = round(random.uniform(0.1, 1), 3) # from 10% to 100%
        randomSamplek = math.ceil(k*alpha)
        basicOperations += 1

        if randomSamplek > len(nodes):
            randomSamplek = len(nodes)

        combination, basicOperationsCombinations = self.generateRandomCombination(nodes, randomSamplek)
        basicOperations += basicOperationsCombinations

        # check for undominated nodes
        dominated = set()
        for node in combination:            
            dominated.update({i for i, val in enumerate(adjMatrix[node]) if val == 1}) # store adj nodes of each node in combination set
            basicOperations += 1 + len(adjMatrix[node])
            
        undominatedNodes = set(nodes) - dominated

        coverageUndominatedNodes = {node: 0 for node in undominatedNodes}
        basicOperations += len(undominatedNodes)
        
        for node in undominatedNodes:
            for i in undominatedNodes:
                if i != node and adjMatrix[node][i] == 1: # new node dominate i > +1 basic operation
                        coverageUndominatedNodes[node] += 1 # > +1 basic operation
                        basicOperations += 2 # 1 for verification and the other one for the increment

        # while len(combination) < k:
        #     nodeHeuristic = max(coverageUndominatedNodes, key=coverageUndominatedNodes.get) # new node with higher domination coverage
        #     combination.append(nodeHeuristic) # add node calculated by the heuristic
        #     basicOperations += 2
            
        #     for i in list(undominatedNodes): # copy of undominatedNodes list so it can iterate it and than change it
        #         if adjMatrix[nodeHeuristic][i] == 1: # new node dominate i > +1 basic operation
        #             undominatedNodes.remove(i) # > +1 basic operation
        #             if i in coverageUndominatedNodes:  # Verifica se o nó está no dicionário
        #                 coverageUndominatedNodes.pop(i)
        #                 # coverageUndominatedNodes.pop(nodeHeuristic)
        #             basicOperations += 3 # 1 for verification, one for the increment, and the other for the pop

        #     for i in undominatedNodes:
        #         if adjMatrix[nodeHeuristic][i] == 1: # new node dominate i > +1 basic operation
        #                 coverageUndominatedNodes[node] -= 1 # > +1 basic operation
        #                 basicOperations += 2

        sortedCoverage = sorted(coverageUndominatedNodes.items(), key=lambda item: item[1], reverse=True)
        # print("Sorted coverage:", sortedCoverage)
        idx = 0

        while len(combination) < k:
            if idx >= len(sortedCoverage):
                # if every node is already dominated but the combination is smaller than k
                remainingNodes = [node for node in nodes if node not in combination]
                nodesToAdd = min(k - len(combination), len(remainingNodes))

                combination.extend(remainingNodes[:nodesToAdd])
                basicOperations += len(remainingNodes[:nodesToAdd])
                break

            nodeHeuristic = sortedCoverage[idx][0]
            # print("Node huristic:", nodeHeuristic)
            combination.append(nodeHeuristic)

            idx += 1
            basicOperations += 3

        # while len(combination) < k and undominatedNodes:
        # # Check if there are still undominated nodes to consider
        #     if not coverageUndominatedNodes:
        #         break

        #     nodeHeuristic = max(coverageUndominatedNodes, key=coverageUndominatedNodes.get)  # node with highest coverage
        #     combination.append(nodeHeuristic)  # add node to the domination set
        #     basicOperations += 2  # 1 for the 'max' operation, 1 for the 'append'

        #     # Remove dominated nodes by the newly added node
        #     for i in list(undominatedNodes):  # iterate over a copy of undominatedNodes
        #         if adjMatrix[nodeHeuristic][i] == 1:  # if the new node dominates another
        #             undominatedNodes.remove(i)  # remove dominated node from undominated set
        #             if i in coverageUndominatedNodes:
        #                 coverageUndominatedNodes.pop(i)  # remove the node from coverage dict
        #                 basicOperations += 3  # 1 for check, 1 for removal, 1 for pop operation

        #     # Update coverage for the remaining undominated nodes
        #     for i in undominatedNodes:
        #         if adjMatrix[nodeHeuristic][i] == 1:  # check adjacency
        #             coverageUndominatedNodes[nodeHeuristic] -= 1  # decrease coverage for node
        #             basicOperations += 2

        dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
        basicOperations += basicOperationsDomination # count basic operations of check set domination
        solutionsTested += 1

        if dominantState:
            return alpha, 1, combination, basicOperations, solutionsTested
            
        return alpha, 0, '-', basicOperations, solutionsTested
    
    def randomizedAlgorithm5(self, G, nodes, k):
        """
        Apply a randomized algorithm to check if there is a domination
        set of size k for a given graph G with n nodes.
        Create and verify a random combinations of nodes that have size k.
        This approach combines a degree of randomness with some appropriate heuristics.
        A part of the set will be created as a random sample and the rest of it will be
        formed by applying a heuristic. The diferent proportions between these two methods
        will have in count a value of an alpha that will be the probability of the sample that is random,
        and consequently, the inverse of this probability is the part of the sample that is created with the heuristic.
        The heuristic applied is to choose the nodes with the highest degree from all the available nodes
        that are not yet in the combination, until the size k is completed.
        """

        # calculate execution time
        start = time.time()

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        alpha = round(random.uniform(0.1, 1), 3) # from 10% to 100%
        randomSamplek = math.ceil(k*alpha)
        basicOperations += 1

        if randomSamplek > len(nodes):
            randomSamplek = len(nodes)

        combination, basicOperationsCombinations = self.generateRandomCombination(nodes, randomSamplek)
        basicOperations += basicOperationsCombinations

        degrees, basicOperationsDegrees = self.calculateNodesDegree(adjMatrix)
        basicOperations += basicOperationsDegrees

        sortedDegrees = sorted(degrees.items(), key=lambda item: item[1], reverse=True)
        idx = 0

        while len(combination) < k:

            nodeHeuristic = sortedDegrees[idx][0]
            combination.append(nodeHeuristic)

            idx += 1
            basicOperations += 3

        dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
        basicOperations += basicOperationsDomination # count basic operations of check set domination
        solutionsTested += 1

        if dominantState:
            return alpha, 1, combination, basicOperations, solutionsTested
            
        return alpha, 0, '-', basicOperations, solutionsTested