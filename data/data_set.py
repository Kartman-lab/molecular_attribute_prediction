import pandas as pd 
from analysis.analyse_molecule import molecule_list

def create_dataframe(molecule_list):
    rows = []
    for mol in molecule_list:
        mon_dict = {
            "name": mol.name,
            "smiles": mol.smiles,
            "MolWt": mol.MolWt,
            "MolLogP": mol.MolLogP,
            "NumHDonors": mol.NumHDonors,
            "NumHAcceptors": mol.NumHAcceptors      
            }
        
        rows.append(mon_dict)

    df = pd.DataFrame(rows)
    return df

df = create_dataframe(molecule_list)

df.to_csv("data/dataset.csv", index=False)
df.to_pickle("data/dataset.pkl")