from LinearEquationSystem import LinearEquationSystem
import numpy as np

#Clase encargada de probar convergencia
class ConvergenceChecker:
    #Atributos
    linear_equation_system: LinearEquationSystem

    def __init__(self, linear_equation_system: LinearEquationSystem):
        self.linear_equation_system = linear_equation_system
    
    def is_diagonally_dominant(self):
        matrix = self.linear_equation_system.get_coeff_mat()
        rows, columns = matrix.shape
        for i in range(rows):
            diagonal_term = None
            terms_sum = 0
            for j in range(columns):
                if j == i:
                    diagonal_term = matrix[i, j]
                else:
                    terms_sum += abs(matrix[i, j])
            
            if diagonal_term is None:
                return False
            elif abs(diagonal_term) <  terms_sum:
                return False
        
        return True
            
    def is_symetric_positive_definite(self):
        matrix = self.linear_equation_system.get_coeff_mat()
        if matrix.shape[0] != matrix.shape[1]:
            return False
        if not np.allclose(matrix, matrix.T):
            return False
        
        n = matrix.shape[0]

        for i in range(n, 0, -1):
            sub = matrix[:i, :i]
            determinant_value = np.linalg.det(sub)
            if determinant_value <= 0:
                return False
            
        return True




                