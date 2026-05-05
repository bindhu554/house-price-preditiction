from model import train_model

# Train the model
model = train_model()

# Take user input
sqft = float(input("Enter square feet: "))
bed = int(input("Enter bedrooms: "))
bath = int(input("Enter bathrooms: "))

# Prediction
prediction = model.predict([[sqft, bed, bath]])

print("Predicted House Price:", prediction[0])