import numpy as np #import la bibliotheque numpy
#Creation des matrice ou des objet ndarray de 2D = 2 dimension
#2D (deux dimensions) : signifie que Tu utilises deux indices : un pour la ligne et un pour la colonne (comme dans une matrice).
#ndarray signifie "n-dimensional array" (tableau N-dimensionnel).
matrice = np.array ([[1,2,3],
                     
                    [5,3,5]

],  dtype = float)

print(matrice)



#Creation des matrice des un avec ones() et ones_like()
#La fonction np.ones_like permet de créer un nouveau tableau qui a exactement la même forme (et le même type, par défaut) qu'un tableau donné, mais rempli de 1.

mat = np.ones((2,2),dtype = int)
print("Matrice des uns:",mat)

mat2 = np.ones_like(mat)
print("\nMatrice avec ones_like\n",mat2)


#autres constructeurs

Entier = np.int_([1, 3, 5, 5.2])
print("Constructeur dentier:",Entier)

# constructeur de réels
Reel = np.float64([1, 3, 5, 5.2])
print("\nConstructeur de reel:",Reel)


# constructeur complexes
complexe = np.complex128([(2, 3), (0, 0), (2-1j, 6+2j)])
print("\nConstructeur des complexe:",complexe)

#Maniere classique de le faire
classic = np.array([(2, 3), (0, 0), (2-1j, 6+2j)], dtype=np.complex128)
print("\n Maniere classic de creation:\n", classic)


import numpy as np

# Partie réelle
a = np.array([1, 2, 3])

# Partie imaginaire
b = np.array([4, 5, 6])

# Création de nombres complexes : a + bj
complexes = a + 1j * b

print("Tableau de nombres complexes :\n", complexes)


# créer des matrices ou un objet ndarray de 2D
mat = np.array([[1, 2, 3],
[5, 3, 5]], dtype = float)
print(mat)
# le nombre N de dimension avec ndim
mat.ndim
# le nombre de ligne et de colonnes avec shape en tuple
mat.shape
dim = mat.shape
dim[0] # nombre de ligne
dim[1] # nombre de colonnes