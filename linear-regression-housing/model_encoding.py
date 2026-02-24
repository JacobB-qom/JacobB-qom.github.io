import pandas as pd
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np

#define the database
engine = create_engine("sqlite:///data.db")
base = declarative_base()
session = sessionmaker(bind=engine)()
#define the table
class House(base):
    __tablename__ = "houses"
    id = Column(Integer, primary_key=True)
    size = Column(Float) # numerical figure
    location = Column(String) # categorical variable
    price = Column(Float) # target variable

#create the table
base.metadata.create_all(engine)

#insert  data
data = [
    House(size=1000, location='suburb', price=300000),
    House(size=850, location='city', price=350000),
    House(size=1200, location='suburb', price=330000),
    House(size=950, location='city', price=360000),
    House(size=1100, location='rural', price=200000),
]

#add to db
session.add_all(data)
session.commit()

#load data using pandas
df = pd.read_sql("SELECT * FROM houses", con=engine)
print(df)

#one hot encode the location column
df_encoded = pd.get_dummies(df, columns=["location"], drop_first=True)
print(df_encoded)

#training the model

#define features X and target y
X = df_encoded.drop(columns=["id", "price"])
y = df_encoded["price"]

#split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#train model
model = LinearRegression()
model.fit(X_train, y_train)

#predict
y_pred = model.predict(X_test)

#show model coefficients
np.set_printoptions(suppress=True)
print("Intercept:", model.intercept_)
print("Coefficients:", model.coef_)
print("Feature Names:", X.columns.tolist())


