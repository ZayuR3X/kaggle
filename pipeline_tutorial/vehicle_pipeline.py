import pandas as pd 
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

# Load the dataset
data = pd.read_csv('vehicle_emissions.csv')

print(data.head())
data.info()


# Create a feature set and target variable

X = data.drop(columns=['CO2_Emissions'], axis=1)
y = data['CO2_Emissions']

# Split categorical and numerical features

numerical_cols = ["Model_Year", "Engine_Size", "Cylinders", "Fuel_Consumption_in_City(L/100 km)",\
                    "Fuel_Consumption_in_City_Hwy(L/100 km)", \
                    "Fuel_Consumption_comb(L/100km)", "Smog_Level"]

catogarical_cols = ["Make", "Model", "Vehicle_Class", "Transmission"]

# Start the pipeline /w encoding

numerical_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

# Join the pipelines together

preprocessor = ColumnTransformer(transformers=[
    ('num', numerical_pipeline, numerical_cols),
    ('cat', categorical_pipeline, catogarical_cols)
])

pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('model', RandomForestRegressor())
])

# Split the data into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model

pipeline.fit(X_train, y_train)

prediction = pipeline.predict(X_test)

# Viev the encoded that done 

encoded_cols = pipeline.named_steps['preprocessor'].named_transformers_['cat']['encoder'].get_feature_names_out(catogarical_cols)
#print(encoded_cols)

# Evaluate model accury

mse = mean_squared_error(y_test, prediction)
rmse = np.sqrt(mse)

r2 = r2_score(y_test, prediction)
mea = mean_absolute_error(y_test, prediction)


print(f'Model Performance:')
print(f'R2 Score:{r2}')
print(f'Root Mean Square Error:{rmse}')
print(f'Mean Absolute Error: {mea}')

joblib.dump(pipeline, "vehicle_emission_pipeline.joblib")