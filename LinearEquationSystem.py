import numpy as np

# Representación del sistema de ecuaciones lineales
class LinearEquationSystem:
    #Atributos
    #Representamos el sistema Ax = b
    coeff_mat: np.ndarray #Matriz de coeficientes A
    constants_vector: np.ndarray #Vector de resultados b
    vars_vector: np.ndarray #Vector de incógnitas x

    def __init__(self, coeff_mat:np.ndarray, constants_vector:np.ndarray, vars_vector:np.ndarray):
        self.coeff_mat = coeff_mat
        self.constants_vector = constants_vector
        self.vars_vector = vars_vector
    
    #Getters
    def get_coeff_mat(self):
        return self.coeff_mat
    
    def get_constants_vector(self):
        return self.constants_vector
    
    def get_vars_vector(self):
        return self.vars_vector
    
    """
        Método para intercambiar filas
    """
    def swap_rows(self, i:int, j:int):
        try:
            self.coeff_mat[[i, j]] = self.coeff_mat[[j, i]]
            self.constants_vector[i], self.constants_vector[j] = self.constants_vector[j], self.constants_vector[i]
        except IndexError:
            print(f"Row {i} or row {j} out of bounds.")
            print("Swap could not be made.")
    
    """
        Muestra el sistema en consola
    """
    def __str__(self):
        equations = []
        rows, columns = self.coeff_mat.shape
        for i in range (rows):
            terms = []
            for j in range(columns):
                coeff = self.coeff_mat[i, j]
                if coeff == 0:
                    continue
                var = self.vars_vector[j]

                if coeff == 1:
                    terms.append(f"{var}")
                elif coeff == -1:
                    terms.append(f"-{var}")
                else:
                    terms.append(f"{coeff}{var}")
            
            left = "+".join(terms)
            left = left.replace("+-", "-")
            equation = f"{left} = {self.constants_vector[i]}"
            equations.append(equation)
        
        return "\n".join(equations)

    """
        Retorna el tamaño de la matriz de coeficientes
    """
    def get_coeff_matrix_size(self):
        return self.coeff_mat.shape
