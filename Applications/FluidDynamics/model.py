import numpy as np
import numpy.random as random

def initialisation(matrix_size):
    """
    Create two matrices of the same size:
        - one density matrix : gives the number of unit in each cell. 
        - one direction matrix : each cell contains a list of 9 values corresponding to the direction of the units in the cell

    Parameters :
        matrix_size (tuple[int, int])

    Returns :
        numpy.ndarray : density matrix with one unit in each cell of the first column
        numpy.ndarray : direction matrix with a list of 0s for each cell
    """
    # Create matrix density
    matrix_density = np.zeros(matrix_size)
    matrix_density[0: ,0] = 1

    # Create direction matrix:
    matrix_direction = [[[0 for c in range(0, 9)] for i in range(0, matrix_size[1])] for j in range(0, matrix_size[0])]

    return(matrix_density, matrix_direction)

def update_density(matrix_direction, matrix_size):
    """
    Returns a density matrix given a direction matrix
    
    Parameters :
    matrix_direction: Direction of the fluid for the next step
    matrix_size : size of the matrix

    Returns :
    numpy.ndarray : the new density matrix
    """
    new_density, _ = initialisation(matrix_size)
    for i in range(0, len(matrix_direction)-1):
        for j in range(0, len(matrix_direction[0])-1):
            if j==0 and i==0:
                new_density = Update_rules.col0_UpperBoarder(new_density, matrix_direction, i ,j)
            elif j==0 and i==len(matrix_direction):
                new_density = Update_rules.col0_LowerBoarder(new_density, matrix_direction, i ,j)
            elif j==0 and i!=0 and i!=len(matrix_direction):
                new_density = Update_rules.col0_Default(new_density, matrix_direction, i ,j)
            elif j!=0 and i==0:
                new_density = Update_rules.upperBoarder(new_density, matrix_direction, i ,j)
            elif j!=0 and i==(len(matrix_direction)):
                new_density = Update_rules.lowerBoarder(new_density, matrix_direction, i ,j)
            else:
                new_density = Update_rules.default(new_density, matrix_direction, i ,j)

    # Verify that cell from the first columns are all equal to 1
    new_density[0: ,0] = 1

    return(new_density)
    
def transition_func(matrix_density, matrix_direction):
    """
    Attributes a direction to each unit of fluid and update the density matrix
    
    Parameters :
    matrix_density: Number of unit of fluid in each cell
    matrix_direction: Direction of the fluid for the next step

    Returns :
    
    """
    for i in range(0, np.shape(matrix_density)[0]):
        for j in range(0, np.shape(matrix_density)[1]):
            if j==0 and i==0 and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col0_UpperBoarder(int(matrix_density[i,j]))
            elif j==0 and i==len(matrix_direction) and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col0_LowerBoarder(int(matrix_density[i,j]))
            elif j==0 and i!=0 and i!=len(matrix_direction) and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col0_LowerBoarder(int(matrix_density[i,j]))
            elif j==1 and i==0 and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col1_UpperBoarder(int(matrix_density[i,j]))
            elif j==1 and i==len(matrix_direction) and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col1_LowerBoarder(int(matrix_density[i,j]))
            elif j==1 and i!=0 and i!=len(matrix_direction) and matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.col1_Default(int(matrix_density[i,j]))
            elif j!=0 and i==0 and matrix_density[i,j]!=0:
               matrix_direction[i][j] = Directions_rules.upperBoarder(int(matrix_density[i,j]))
            elif j!=0 and i==(len(matrix_direction)) and matrix_density[i,j]!=0:
                matrix_direction[i][j]= Directions_rules.lowerBoarder(int(matrix_density[i,j]))
            elif matrix_density[i,j]!=0:
                matrix_direction[i][j] = Directions_rules.default(int(matrix_density[i,j]))

    matrix_density=update_density(matrix_direction, np.shape(matrix_density))

    return matrix_density

class Directions_rules:
    """
    Class containing the direction probability rules for all cases

    Methods
    -------
    - default
    - upperBoarder
    - lowerBoarder
    - col0_Default
    - col0_UpperBoarder
    - col0_LowerBoarder
    - col1_Default
    - col1_UpperBoarder
    - col1_LowerBoarder
    """

    @staticmethod
    def default(density):
        """
        Allocate a new direction to each unit (density)
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.08 :
                direction[0] += 1
            elif 0.08 < p <= 0.16 :
                direction[1] += 1
            elif 0.16 < p <= 0.32 :
                direction[2] += 1
            elif 0.32 < p <= 0.4 :
                direction[3] += 1
            elif 0.4 < p <= 0.52 :
                direction[4] += 1
            elif 0.52 < p <= 0.68 :
                direction[5] += 1
            elif 0.68 < p <= 0.76 :
                direction[6] += 1
            elif 0.76 < p <= 0.84 :
                direction[7] += 1
            else:
                direction[8] += 1
        return direction
    
    @staticmethod
    def upperBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the upper boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.1 :
                direction[3] += 1
            elif 0.1 < p <= 0.25 :
                direction[4] += 1
            elif 0.25 < p <= 0.5 :
                direction[5] += 1
            elif 0.5 < p <= 0.6 :
                direction[6] += 1
            elif 0.6 < p <= 0.75 :
                direction[7] += 1
            else:
                direction[8] += 1
        return direction
    
    @staticmethod
    def lowerBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the lower boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.1 :
                direction[1] += 1
            elif 0.1 < p <= 0.25 :
                direction[2] += 1
            elif 0.25 < p <= 0.5 :
                direction[3] += 1
            elif 0.5 < p <= 0.6 :
                direction[4] += 1
            elif 0.6 < p <= 0.75 :
                direction[5] += 1
            else:
                direction[6] += 1
        return direction
    
    @staticmethod
    def col0_Default(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the first column.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.3 :
                direction[2] += 1
            elif 0.3 < p <= 0.8:
                direction[5] += 1
            else:
                direction[8] += 1
        return direction

    @staticmethod
    def col0_UpperBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the first column and upper boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.5 :
                direction[5] += 1
            else:
                direction[8] += 1
        return direction
    
    @staticmethod
    def col0_LowerBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the first column and lower boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.5 :
                direction[2] += 1
            else:
                direction[5] += 1
        return direction
    
    @staticmethod
    def col1_Default(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the second column.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.05 :
                direction[1] += 1
            elif 0.05 < p <= 0.3 :
                direction[2] += 1
            elif 0.3 < p <= 0.45 :
                direction[4] += 1
            elif 0.45 < p <= 0.7 :
                direction[5] += 1
            elif 0.7 < p <= 0.75 :
                direction[7] += 1
            else:
                direction[8] += 1
        return direction

    @staticmethod
    def col1_UpperBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the second column and upper boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.2 :
                direction[5] += 1
            elif 0.2 < p <= 0.5 :
                direction[6] += 1
            elif 0.5 < p <= 0.7 :
                direction[7] += 1
            else:
                direction[8] += 1
        return direction
    
    @staticmethod
    def col1_LowerBoarder(density):
        """
        Allocate a new direction to each unit (density). Special set of rules for cell on the second column and lower boarder.
        
        Parameters :
            density (int) : number of unit available
            
        Returns :
            list : allocated directions
        """
        direction = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for d in range(0, density):
            p = random.random()
            if p <= 0.2 :
                direction[2] += 1
            elif 0.2 < p <= 0.5 :
                direction[3] += 1
            elif 0.5 < p <= 0.7 :
                direction[5] += 1
            else:
                direction[6] += 1
        return direction
    
class Update_rules:
    """
    Class considering all possible cases to avoid out of bond when updating the density matrix

    Methods
    -------
    - default
    - upperBoarder
    - lowerBoarder
    - col0_Default
    - col0_UpperBoarder
    - col0_LowerBoarder
    """

    @staticmethod
    def default(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix
        
        Parameters :
            direction (list) : direction of each unit
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i-1, j-1] += matrix_direction[i][j][0]
        matrix_density[i-1, j] += matrix_direction[i][j][1]
        matrix_density[i-1, j+1] += matrix_direction[i][j][2]
        matrix_density[i, j-1] += matrix_direction[i][j][3]
        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]
        matrix_density[i+1, j-1] += matrix_direction[i][j][6]
        matrix_density[i+1, j] += matrix_direction[i][j][7]
        matrix_density[i+1, j+1] += matrix_direction[i][j][8]
    
        return matrix_density
    

    @staticmethod
    def upperBoarder(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix. Special set of rules for cell on the upper boarder.
        
        Parameters :
            matrix_density (numpy.ndarray) : matrix containing the density values
            matrix_direction (numpy.ndarray) : matrix containing all the directions
            i : line number
            j : column number
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i, j-1] += matrix_direction[i][j][3]
        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]
        matrix_density[i+1, j-1] += matrix_direction[i][j][6]
        matrix_density[i+1, j] += matrix_direction[i][j][7]
        matrix_density[i+1, j+1] += matrix_direction[i][j][8]

        return matrix_density
    
    @staticmethod
    def lowerBoarder(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix. Special set of rules for cell on the lower boarder.
        
        Parameters :
            matrix_density (numpy.ndarray) : matrix containing the density values
            matrix_direction (numpy.ndarray) : matrix containing all the directions
            i : line number
            j : column number
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i-1, j-1] += matrix_direction[i][j][0]
        matrix_density[i-1, j] += matrix_direction[i][j][1]
        matrix_density[i-1, j+1] += matrix_direction[i][j][2]
        matrix_density[i, j-1] += matrix_direction[i][j][3]
        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]

        return matrix_density
    
    
    @staticmethod
    def col0_Default(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix. Special set of rules for cell on the fist column.
        
        Parameters :
            matrix_density (numpy.ndarray) : matrix containing the density values
            matrix_direction (numpy.ndarray) : matrix containing all the directions
            i : line number
            j : column number
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i-1, j] += matrix_direction[i][j][1]
        matrix_density[i-1, j+1] += matrix_direction[i][j][2]
        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]
        matrix_density[i+1, j] += matrix_direction[i][j][7]
        matrix_density[i+1, j+1] += matrix_direction[i][j][8]

        return matrix_density
    

    @staticmethod
    def col0_UpperBoarder(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix. Special set of rules for cell on the first column upper boarder.
        
        Parameters :
            matrix_density (numpy.ndarray) : matrix containing the density values
            matrix_direction (numpy.ndarray) : matrix containing all the directions
            i : line number
            j : column number
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]
        matrix_density[i+1, j] += matrix_direction[i][j][7]
        matrix_density[i+1, j+1] += matrix_direction[i][j][8]

        return matrix_density
    
    
    @staticmethod
    def col0_LowerBoarder(matrix_density, matrix_direction, i ,j):
        """
        Update the density matrix. Special set of rules for cell on the upper boarder.
        
        Parameters :
            matrix_density (numpy.ndarray) : matrix containing the density values
            matrix_direction (numpy.ndarray) : matrix containing all the directions
            i : line number
            j : column number
            
        Returns :
            numpy.ndarray : updated density matrix
        """

        matrix_density[i-1, j] += matrix_direction[i][j][1]
        matrix_density[i-1, j+1] += matrix_direction[i][j][2]
        matrix_density[i, j] += matrix_direction[i][j][4]
        matrix_density[i, j+1] += matrix_direction[i][j][5]

        return matrix_density