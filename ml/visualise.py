import matplotlib.pyplot as plt


def graph_result(y_test, y_pred):
    plt.scatter(range(len(y_test)), y_test, color="blue", label="Données réelles")
    plt.scatter(range(len(y_pred)), y_pred, color="green", label="Données prédites")
    plt.xlabel("MolLogP réel")
    plt.ylabel("MolLogP prédit")
    plt.title("Comparaison : valeurs réelles vs prédites")
    plt.show()
