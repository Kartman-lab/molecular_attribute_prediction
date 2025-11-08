from rdkit import Chem
from rdkit.Chem import Draw

# Créer une molécule à partir d'une chaîne SMILES
mol = Chem.MolFromSmiles("CCO")  # éthanol
# Afficher l'image 2D de la molécule
img = Draw.MolToImage(mol)
img.show()
