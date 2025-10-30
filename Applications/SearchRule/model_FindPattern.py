import numpy.random as random
import numpy as np
import itertools
import json

def load_matrix(file):
    """
    Function to load a matrix from a json file
    
    Parameters :
        path (str) : path to the json file
    
    Returns :
        np.ndarray : loaded matrix
    """
    
    with open(file, 'r') as f:
        m = json.load(f)
    m = np.array(m)
    return m


def EncodingPattern():
    """
    Encode a random transition rule based on the current cell states and the states of the neighbouring cells.

    Returns:
        dict:
            - keys are nine-digit strings where the first digit is the initial state of the cell (0 = dead, 1 = alive) and the rest represent the state of the neighbours starting on the starting from the upper-left corner and circling clockwise
            - values are the resulting state
    """

    # List of all possible combination
    combination = list(itertools.product([0, 1], repeat=9))

    keys = []
    for i in combination:
        # Convert tuple into string
        keys.append(''.join(str(val) for val in i))
    values = random.randint(0, 2, size=len(keys)).tolist()

    rule = dict(zip(keys, values))

    return rule


def CellularAutomaton_pattern(rule, matrix, time=100):
    """
    Update a matrix according to given rule.

    Parameters:
        - rule (dict): encoded rule based on the current cell states and that of its neighbouring cells
        - matrix (np.ndarray): initial 2D matrix representing the cellular automaton
        - time (int, optional): number of iterations to update the matrix. Default=100

    Returns:
        np.ndarray: updated matrix after applying the rule for the given number of iterations.
    """
    rows, columns = matrix.shape
    for t in range(time):
        m_new = np.zeros(shape=(rows, columns), dtype=int)
        for i in range (rows):
            for j in range (columns):

                # Retrieve key code 
                key = (str(matrix[i, j]) 
                       + str(matrix[(i - 1) % rows, (j - 1) % columns])
                       + str(matrix[(i - 1) % rows, j % columns])
                       + str(matrix[(i - 1) % rows, (j + 1) % columns])
                       + str(matrix[i % rows, (j - 1) % columns])
                       + str(matrix[i % rows, (j + 1) % columns])
                       + str(matrix[(i + 1) % rows, (j - 1) % columns])
                       + str(matrix[(i + 1) % rows, j % columns])
                       + str(matrix[(i + 1) % rows, (j + 1) % columns])
                )

                # Replace cell by its value from the rule if the pattern is in the rule
                if key in rule:
                    m_new[i,j] = rule[key]
                else:
                    m_new[i,j] = matrix[i,j]

        matrix = m_new

    return matrix


def select_best(population_fitness, n=4, keep_score=False):
    """
    Select the rules with the highest fitness scores
    
    Parameters:
        - population_fitness (list): set of rules and their fitness score
        - n (int): number of rules selected. Default = 4
    
    Returns:
        list: n best rules
    """
    population_fitness.sort(key=lambda tup: tup[1], reverse=True)

    if keep_score:
        selected_rules = [i for i in population_fitness[0:n]] 

    else:
        selected_rules = [i[0] for i in population_fitness[0:n]] 

    return selected_rules


def crossover_half(parent1, parent2):
    """
    Combine half rules of two distinct parents into a new rule
    
    Parameters:
        - parent1 (dict): rule of the first parent
        - parent2 (dict): rule of the second parent
    
    Returns:
        dict: new rule combining the first half of parent1 and the second half of parent2
    """

    half_rule = int(len(parent1)/2)
    rule = dict(itertools.islice(parent1.items(), half_rule))
    rule.update(dict(itertools.islice(parent2.items(), half_rule, int(len(parent2)))))

    return rule


def mutation(rule, mutation_rate=0.1):
    """
    Apply random mutations (in place) to a rule.

    Parameters:
        - rule (dict): chromosome encoding the rule (set of conditions)
        - mutation_rate (float): probability for each condition to flip (0 -> 1 or 1 -> 0). Default = 0.1

    Return:
        dict: mutated rule
    """

    for i in rule:
        if random.random() < mutation_rate:
            rule[i] = (rule[i]+1) %2
    
    return rule


def score_function(matrix, target):
    """
    Give a score based on the similarity of the matrix to the target pattern
    
    Parameters:
        - matrix (np.ndarray) : matrix to evaluate
        - target (np.ndarray) : target pattern
    
    Returns:
        (int) : score
    """

    score = float(0)

    # Allocates points if the number of living cells is within a range close to the target
    if np.sum(target)-50 <= np.sum(matrix) <= np.sum(target)+50:
        score = score + 20
    elif np.sum(target)-100 <= np.sum(matrix) <= np.sum(target)+100:
        score = score + 10

    # Allocates or deducts points if the following conditions are met
    row, col = matrix.shape
    for i in range(0, row):
        for j in range(0, col):
            if target[i, j] == 1 and matrix[i ,j] == target[i ,j]:
                score = score + 10
            elif target[i, j] == 0 and matrix[i, j] == 1:
                score = score -1
            elif target[i, j] == 1 and matrix[i, j] == 0:
                score = score - 5

    return score

