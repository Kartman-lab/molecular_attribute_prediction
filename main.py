from ml.train_model import load_data, split_data, train_model, evalutate_model, prediciton
from ml.visualise import graph_result

if __name__ == "__main__":
    df = load_data()
    X_train, X_test, y_train, y_test = split_data(df)
    model = train_model(X_train, y_train)
    y_pred = prediciton(model, X_test)
    evalutate_model(y_pred, y_test)
    graph_result(y_test, y_pred)