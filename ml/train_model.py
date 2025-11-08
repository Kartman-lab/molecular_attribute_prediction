import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# Construit le chemin complet vers ton dataset
base_dir = os.path.dirname(os.path.dirname(__file__))  # <- remonte d'un dossier depuis ml/
data_path = os.path.join(base_dir, "data", "dataset.csv")


def load_data():    
    return pd.read_csv(data_path)
    

"""
print(df.shape)
print(df.head())

print("Inspection des données : ")
print(df.info())
print(df.describe())
print(df.isnull().sum())
"""

def split_data(df):
    #features d'entrainement
    X = df[["MolWt", "NumHDonors", "NumHAcceptors"]]
    #cible de prédiction
    y = df[["MolLogP"]]

    return train_test_split(X, y, test_size=0.2, random_state=80)

def train_model(X_train, y_train):
    #instancition du model de régression linéaire
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

def prediciton(model, X_test):
    #prédictio de y avec les données test
    return model.predict(X_test)
   

def evalutate_model(y_pred, y_test):
    #caclcul moyen d'erreurs de la fonction quadratique
    mse = mean_squared_error(y_test, y_pred)

    #coeff de détermination (1 => model parfait, 0 => ne prédit rien, cible => 0.80)
    r2 = r2_score(y_test, y_pred)

    print(f"MSE : {mse: .3f}")
    print(f"R² : {r2:.3f}")
    return mse, r2