import pandas as pd
from sklearn.linear_model import LinearRegression

def train_model():
    # Load dataset
    data = pd.read_csv("data.csv")

    # Features and target
    X = data[['square_feet', 'bedrooms', 'bathrooms']]
    y = data['price']

    # Create model
    model = LinearRegression()

    # Train model
    model.fit(X, y)

    return model