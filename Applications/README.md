# Applications

In this section, I present two illustrative applications of cellular automata:
- Using cellular automata and genetic algorithms to discover the optimal rule set that reconstructs a given target pattern
- Fluid dynamics modelling using probabilistic direction rules  


## Finding the best rule to retrieve a pattern
This section uses the genetic algorithm introduced previously, with a few adjustments to adapt it to the current problem:
- The algorithm takes as input a source file and a target file, both containing matrices stored in `.json` format.
- Since parameter tuning is not the focus here, the algorithm keeps only the top 5 rules at each generation and uses a fixed mutation rate of 0.05.
- Elitism is applied: the best individuals from each generation are preserved to ensure that the best solutions are not lost when creating the next population.
- The programme returns a `.json` file containing the best rules and their associated scores, along with a `.png` image showing the final state of the cellular automaton.

The program can be run from a terminal using the command :

```bash
python3 FindPattern.py -i input_file -t target_file
```

An example of the input files (`input.json` and `target_spiral.json`) is given in the corresponding folder.


## Modelling fluid dynamics
This section presents a highly simplified fluid‑dynamics model based on a cellular automaton. At each time step, a particle move from its current cell to a neighbouring one according to a predefined probabilistic rule. More precisely, a particle located at position (i,j) at time t has a probability p of moving to (i+r,j+r) at time t+1, where r is an integer randomly chosen from −1,0,1.

The model relies on two matrices :
- a density matrix that stores the number of particles in each cell
- a direction matrix that stores the movement directions assigned to the particles and is used to update the density matrix at each step.

The program outputs either a 2D animation showing the evolution of the density field over time or a set of 3D snapshots illustrating the system at selected time steps.

The program can be run from a terminal using the command :

```bash
python3 Fluids.py -s 10 15 --type 2D
```