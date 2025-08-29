#Creation d'un tableau avec numpy
#Avant d'utiliser num il est necessaire de l'installer avec la commande pip install numpy
#Pour cela il faut au prealable creer un environnement virtuel avec la commande: python3 -m venv nomDeL'environnement
#Puis l'activer avec: source nomDeLenviroment/bin/activate avant de lancer la commande pip afin d'eviter les conflit


#importation de la bibliotheque  avec pour alias np
import numpy as np
#Creation d'un tableau de 3 element de type entier avec l'utilisation empty pour initialiser avec des valeur aleatoire
b =np.empty(3, dtype=int)
#print("Matrice b\n",b)

#Creation d'un tableau de 2 ligne et 2 colonne avec rempli avec des valeur aleatoire
a = np.empty([2,2], dtype = int)
print("Matrice a:",a)


#Creation d'un tableau de 3 ligne et 3 colonne avec rempli avec des valeur aleatoire
c = np.empty([3,3], dtype = int)
print("Matrice c\n",c)



#Creation d'un tableau de 2 element rempli avec des 0
z = np.zeros(2, dtype=int)
print("\nMatrice z:",z)



#Creation d'un tableau de 2 ligne et 2 colonne  rempli avec des 0
zz = np.zeros([2,2], dtype=int)
print("\nMatrice zz:\n",zz)



#Creation d'un tableau de 2 ligne et 2 colonne  rempli avec des 0
zzz = np.zeros([3,3], dtype=int)
print("\nMatrice zzz:\n",zzz)





