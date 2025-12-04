"""programme principal du module asciiart"""

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs

import sys
sys.setrecursionlimit(2000)
#### Fonctions secondaires

def artcode_i(s: str) -> list:
    """retourne la liste de tuples
        encodant une chaîne 
        de caractères passée en argument selon 
        un algorithme itératif
    Args:
        s (str): la chaîne de caractères à encoder
    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    resultat = []
    count = 1
    if s == "":
        return []
    for i in range(1,len(s)):
        if s[i] == s[i - 1]:
            count+=1
        else:
            resultat.append((s[i-1],count))
            count = 1
    resultat.append((s[-1], count))
    return resultat

def artcode_r(s: str) -> list:
    """retourne la liste de tuples encodant 
    une chaîne 
    de caractères passée en argument 
    selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    # cas de base
    # recherche nombre de caractères identiques au premier
    # appel récursif
    if s =="":
        return []
    i = 0
    while i < len(s) and s[i] == s[0]:
        i += 1
    return [(s[0], i)] + artcode_r(s[i:])

#### Fonction principale

def main():
    """fonction principale du module asciiart"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
