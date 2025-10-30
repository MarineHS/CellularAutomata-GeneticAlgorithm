from model_FindPattern import *
import numpy.random as random
import json
import argparse
import matplotlib.pyplot as plt

### Main function 
def search_algorithm(input, target):
    """
    Returns the best rule to reach a target pattern
    
    Parameters :
        - input (str) : path to the json file with the input matrix
        - target (str) : path to the json file with the pattern to retrieve

    Returns :
        - json : best rule and score
        - png : image of the final state of the cellular automaton
    """

    # Set parameters
    N = 20 # Population size
    generation = 10
    n_select = 5
    mutation_rate = 0.05

    # Create the initial population
    population = [EncodingPattern() for i in range(N)]

    # Load target and input matrices
    matrix_input = load_matrix(input)
    matrix_target = load_matrix(target)

    # Start genetic algorithm and run until last generation or perfect score
    score_max = score_function(matrix_target, matrix_target)
    score_best = -5000
    g = 0
    while g < generation:
        # Evaluate score
        for rule in range(N):
            final_CA = CellularAutomaton_pattern(population[rule], matrix_input, time=100)
            fitness_score = score_function(final_CA, matrix_target)
            if fitness_score > score_best:
                score_best = fitness_score
            population[rule] = (population[rule], round(fitness_score, 4))
            if fitness_score == score_max: # Stop the function if one rule is found
                return population[rule]

        # Select parent rules
        selected_rules = select_best(population, n_select)
        
        # Keep the best rules and create new rules with crossover and mutation
        new_pop = selected_rules
        for i in range(N - n_select):
            parent1, parent2 = random.choice(selected_rules, size=2, replace=False)
            new_rule = crossover_half(parent1, parent2)
            new_rule = mutation(new_rule, mutation_rate)
            new_pop.append(new_rule)
        population = new_pop
        g = g+1
    
    # If the best rule was not found return 3 rules from the last population with the highest score
    for rule in range(N):
        final_CA = CellularAutomaton_pattern(population[rule], matrix_input, time=500)
        fitness_score = score_function(final_CA, matrix_target)
        population[rule] = (population[rule], round(fitness_score), 4)
    best_rules = select_best(population, 3, keep_score=True)
    
    # Save the results in a json file
    with open("BestRules.json", 'w') as file:
        json.dump([i for i in best_rules], file, indent=4)

    # Save the final the final state of the cellular automaton as png
    for i in range(3):
        final_CA = CellularAutomaton_pattern(best_rules[i][0], matrix_input, time=100)
        fig, ax = plt.subplots()
        ax.set_axis_off()
        im = ax.imshow(final_CA, cmap="Greys")
        im.figure.savefig('FinalAutomaton_Rule' + str(i+1) + '.png')
    
### Parse the arguments
if __name__ == "__main__":

    parser = argparse.ArgumentParser(description='Run SearchAlgorithm')
    parser.add_argument('-i', '--input', type=str, required=True, help='Path to json file with input matrix')
    parser.add_argument('-t', '--target', type=str, required=True, help='Path to json file with target pattern')
    args = parser.parse_args()

    search_algorithm(args.input, args.target)
