from LinearEquationSystem import LinearEquationSystem
import tkinter as tk
from tkinter import filedialog
import pandas as pd

# Clase para usar funciones útiles
class Utilities:
    @staticmethod
    def fix_diagonal(system:LinearEquationSystem):
        matrix = system.get_coeff_mat()
        rows, columns = matrix.shape
        for i in range(columns):
            if matrix[i, i] != 0:
                continue

            swap_row = None
            for k in range(i+1, rows):
                if matrix[k,i] != 0:
                    swap_row = k
                    break
            
            if swap_row is None:
                raise ValueError(f"No se puede evitar cero en la diagonal en la posición {i}")

            system.swap_rows(i, swap_row)
    
    @staticmethod
    def upload_excel():
        root = tk.Tk()
        root.withdraw()

        directory_route = filedialog.askopenfilename(title="Selecciona el archivo de Excel", 
                                                     filetypes=[("Archivos de Excel", "*.xlsx *.xls")])
        
        if directory_route is not None:
            print(f"Archivo seleccionado: {directory_route}")
            try:
                df = pd.read_excel(directory_route, header=None)
                if df.isna().any().any():
                    print("Casillas vacías, por favor rellene con valores faltantes.")
                    return None, None, None
                
                df_numeric = df.iloc[:, :-2]
                df_independent = df.iloc[:, -1]
                if df_numeric.apply(pd.to_numeric, errors="coerce").isna().any().any():
                    print("Matriz de coeficientes con términos no numéricos.")
                    return None, None, None
                elif df_independent.apply(pd.to_numeric, errors="coerce").isna().any().any():
                    print("Vector de términos independientes con términos no numéricos.")
                    return None, None, None

                print(f"Archivo cargado con éxito!")
                print(df.head())
                
                matrix = df.iloc[:, :-2].to_numpy()
                variables = df.iloc[:, -2].to_numpy()
                independent_values = df.iloc[:, -1].to_numpy()

                return matrix, independent_values, variables
            except Exception as e:
                print(f"Error al subir el archivo: {e}")
                return None, None, None

        return None, None, None
    @staticmethod
    def verify_int(a:int, b:int, message:str):
        while True:
            try:
                print(message)
                x = int(input())
                if x < a or x > b:
                    print("El número ingresado no es válido.")
                else:
                    return x
            except ValueError:
                print("El valor ingresado no es un número.")
    
    @staticmethod
    def read_number(message:str):
        while True:
            try:
                print(message)
                x = float(input())
                return x
            except ValueError:
                print("El valor ingresado no es un número.")


    

