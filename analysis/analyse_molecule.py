from models.molecule import Molecule
from rdkit import Chem
import random

fragments = ["CC", "CO", "CCC", "C=O", "C1CC1", "C1=CC=CC=C1", "CN", "COC"]
molecule_list = []

for i in range(100):
    smi = "".join(random.choices(fragments, k=2))
    mol = Chem.MolFromSmiles(smi)
    if mol:
        mol_obj = Molecule(name=f"Mol_{i+1}", smiles=smi)
        molecule_list.append(mol_obj)

