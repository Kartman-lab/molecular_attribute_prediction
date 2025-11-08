from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski

class Molecule:
    def __init__(self, name, smiles):
        self.name = name 
        self.smiles = smiles 
        self.mol = Chem.MolFromSmiles(smiles)
        self.MolWt = Descriptors.MolWt(self.mol)
        self.MolLogP = Descriptors.MolLogP(self.mol)
        self.NumHDonors = Lipinski.NumHDonors(self.mol)
        self.NumHAcceptors = Lipinski.NumHAcceptors(self.mol)