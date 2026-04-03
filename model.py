import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# LOAD DATA
df = pd.read_csv(r"C:\Users\sasiv\OneDrive\Desktop\Sasi Vardhan\Projects\Antibiotic-Resistance-AI\Bacteria_dataset_Multiresictance.csv")

# RENAME
df = df.rename(columns={"Souches": "Bacteria"})

# CLEAN
df['Bacteria'] = df['Bacteria'].astype(str).str.lower()
df['Bacteria'] = df['Bacteria'].str.replace(r'^s\d+\s*', '', regex=True)
df['Bacteria'] = df['Bacteria'].str.strip()

# ANTIBIOTICS
antibiotics = [
    'AMX/AMP','AMC','CZ','FOX','CTX/CRO','IPM','GEN','AN',
    'Acide nalidixique','ofx','CIP','C','Co-trimoxazole',
    'Furanes','colistine'
]

# MELT
df_long = df.melt(
    id_vars=["Bacteria"],
    value_vars=antibiotics,
    var_name="Antibiotic",
    value_name="Result"
)

df_long = df_long.dropna()

df_long['Result'] = df_long['Result'].astype(str).str.strip().str.lower()

mapping = {'resistant': 1, 'susceptible': 0, 'intermediate': 2}
df_long['Result'] = df_long['Result'].map(mapping)

df_long = df_long.dropna()

# ENCODE
le_bacteria = LabelEncoder()
le_antibiotic = LabelEncoder()

df_long['Bacteria'] = le_bacteria.fit_transform(df_long['Bacteria'])
df_long['Antibiotic'] = le_antibiotic.fit_transform(df_long['Antibiotic'])

# TRAIN
X = df_long[['Bacteria','Antibiotic']]
y = df_long['Result']

model = RandomForestClassifier()
model.fit(X, y)

# SAVE
pickle.dump(model, open("model.pkl","wb"))
pickle.dump(le_bacteria, open("bacteria_encoder.pkl","wb"))
pickle.dump(le_antibiotic, open("antibiotic_encoder.pkl","wb"))

print("✅ Model trained and saved")