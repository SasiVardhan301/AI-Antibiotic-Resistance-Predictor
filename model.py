import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# LOAD DATA (keep file in same folder)
df = pd.read_csv(r"C:\Users\sasiv\OneDrive\Desktop\Sasi Vardhan\Projects\Antibiotic-Resistance-AI\Bacteria_dataset_Multiresictance.csv")
# RENAME
df = df.rename(columns={"Souches": "Bacteria"})

# CLEAN BACTERIA
df['Bacteria'] = df['Bacteria'].astype(str).str.lower()
df['Bacteria'] = df['Bacteria'].str.replace(r'^s\d+\s*', '', regex=True)
df['Bacteria'] = df['Bacteria'].str.strip()

# ANTIBIOTICS
antibiotics = [
    'AMX/AMP','AMC','CZ','FOX','CTX/CRO','IPM','GEN','AN',
    'Acide nalidixique','ofx','CIP','C','Co-trimoxazole',
    'Furanes','colistine'
]

# CONVERT TO LONG FORMAT
df_long = df.melt(
    id_vars=["Bacteria"],
    value_vars=antibiotics,
    var_name="Antibiotic",
    value_name="Result"
)

# CLEAN
df_long = df_long.dropna()

df_long['Bacteria'] = df_long['Bacteria'].astype(str).str.lower().str.strip()
df_long['Bacteria'] = df_long['Bacteria'].str.replace(r'^s\d+\s*', '', regex=True)

df_long['Antibiotic'] = df_long['Antibiotic'].astype(str).str.strip()
df_long['Result'] = df_long['Result'].astype(str).str.strip().str.lower()

# MAP LABELS
mapping = {'resistant': 1, 'susceptible': 0, 'intermediate': 2}
df_long['Result'] = df_long['Result'].map(mapping)

df_long = df_long.dropna()

# ENCODE
le_bacteria = LabelEncoder()
le_antibiotic = LabelEncoder()

df_long['Bacteria'] = le_bacteria.fit_transform(df_long['Bacteria'])
df_long['Antibiotic'] = le_antibiotic.fit_transform(df_long['Antibiotic'])

# TRAIN MODEL
X = df_long[['Bacteria','Antibiotic']]
y = df_long['Result']

model = RandomForestClassifier()
model.fit(X, y)

# SAVE FILES
pickle.dump(model, open("model.pkl","wb"))
pickle.dump(le_bacteria, open("bacteria_encoder.pkl","wb"))
pickle.dump(le_antibiotic, open("antibiotic_encoder.pkl","wb"))

# SAVE CLEAN LIST
bacteria_list = le_bacteria.inverse_transform(range(len(le_bacteria.classes_)))
pickle.dump(bacteria_list, open("bacteria_list.pkl","wb"))

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model.fit(X_train, y_train)
preds = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, preds))

print("✅ Model training complete!")