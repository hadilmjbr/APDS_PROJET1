import numpy as np
import pandas as pd

def generate_random_sales(min_val, max_val, size):
    return np.random.randint(min_val, max_val + 1, size)
#générer les données des ventes .Cette fonction crée un tableau de nombres aléatoires entre deux valeurs (min et max).
#On l’utilise pour simuler les ventes de chaque produit.