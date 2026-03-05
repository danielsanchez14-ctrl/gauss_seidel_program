from LinearEquationSystem import LinearEquationSystem
from ConvergenceChecker import ConvergenceChecker
from Utilities import Utilities
from GaussSeidelAlgorithm import GaussSeidelAlgorithm

class App:
    @staticmethod
    def main():
        print("SOLUCIONADOR DE SISTEMAS DE ECUACIONES LINEALES - GAUSS SEIDEL")
        system = None
        checker = None
        solver = None
        while True:
            print("Seleccione una opción:")
            print("1. Subir nuevo sistema de ecuaciones.")
            print("2. Ejecutar algorítmo.")
            print("3. Salir.")
            selection = Utilities.verify_int(1, 3, "Ingresa tu elección aquí: ")

            match selection:
                case 1:
                    print("Sube tu sistema de ecuaciones.")
                    print("Elige el archivo de excel.")
                    print("El sistema debe ser de la forma matricial Ax = b")
                    matrix, independent_values, variables = Utilities.upload_excel()
                    if matrix is not None and independent_values is not None and variables is not None:
                        system = LinearEquationSystem(matrix, independent_values, variables)
                        print("Sistema creado exitosamente en memoria:")
                        print(system)
                    else:
                        print("No se encontró el sistema completo, regresando al menú...")
                case 2:
                    if system:
                        checker = ConvergenceChecker(system)
                        if not (checker.is_diagonally_dominant() or checker.is_symetric_positive_definite()):
                            Utilities.fix_diagonal(system)
                            if not (checker.is_diagonally_dominant() or checker.is_symetric_positive_definite()):
                                print("El sistema no cumple con los criterios de convergencia.")
                                print("Regresando al menú...")
                            else:
                                print(f"Diagonalmente dominante: {checker.is_diagonally_dominant()}")
                                print(f"Simétrico definido positivo: {checker.is_symetric_positive_definite()}")
                                solver = GaussSeidelAlgorithm(system)
                                selection = Utilities.verify_int(1, 1000, "Indique las iteraciones (1 hasta 1000 máximo):")
                                conjecture = [0]*len(system.get_vars_vector())
                                for i, variable in enumerate(system.get_vars_vector()):
                                    conjecture[i] = Utilities.read_number(f"Escribe la conjetura inicial para la variable: {variable}")
                                    
                                solver.execute(conjecture, selection)
                                print("Resultados:")
                                solver.show_tabulation()
                        else:
                            print(f"Diagonalmente dominante: {checker.is_diagonally_dominant()}")
                            print(f"Simétrico definido positivo: {checker.is_symetric_positive_definite()}")
                            solver = GaussSeidelAlgorithm(system)
                            selection = Utilities.verify_int(1, 1000, "Indique las iteraciones (1 hasta 1000 máximo):")
                            conjecture = [0]*len(system.get_vars_vector())
                            for i, variable in enumerate(system.get_vars_vector()):
                                conjecture[i] = Utilities.read_number(f"Escribe la conjetura inicial para la variable: {variable}")
                                    
                            solver.execute(conjecture, selection)
                            print("Resultados:")
                            solver.show_tabulation()
                    else:
                        print("No hay sistema de ecuaciones en memoria, súbalo primero en la opción 1 del menú.")
                case 3:
                    print("Finalizando el programa.")
                    break
                case _:
                    print("Opción no válida.")

if __name__ == "__main__":
    App.main()