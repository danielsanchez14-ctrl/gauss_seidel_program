from collections import defaultdict
from LinearEquationSystem import LinearEquationSystem
import pandas as pd
from IPython.display import display
#Clase encargada de representar al algoritmo de Gauss Seidel
class GaussSeidelAlgorithm:
    #Atributos
    linear_equation_system: LinearEquationSystem
    tabulation: dict

    def __init__(self, linear_equation_system:LinearEquationSystem):
        self.linear_equation_system = linear_equation_system
        self.tabulation = defaultdict(list)
        
    
    def execute(self, initial_conjecture:list, max_iter = 100):
        x = initial_conjecture.copy()
        matrix = self.linear_equation_system.get_coeff_mat()
        rows, columns = matrix.shape
        current_iter = 0
        while current_iter < max_iter:
            for j in range(rows):
                terms_sum = 0
                for k in range(columns):
                    if j != k:
                        terms_sum += matrix[j, k]*x[k]

                x[j] = (self.linear_equation_system.get_constants_vector()[j] - terms_sum)/matrix[j, j]

            for value, variable in enumerate(self.linear_equation_system.get_vars_vector()):
                self.tabulation[variable].append(x[value])
            current_iter += 1
    
    def show_tabulation(self):
        df = pd.DataFrame(self.tabulation)
        df.index.name = "Iteración"
        pd.set_option('display.max_rows', 100)
        display(df)
                    
                    

                    

        