import pickle

# LOAD MODEL FILES
model = pickle.load(open("model.pkl","rb"))
le_bacteria = pickle.load(open("bacteria_encoder.pkl","rb"))
le_antibiotic = pickle.load(open("antibiotic_encoder.pkl","rb"))

# PREDICT FUNCTION
def predict(bacteria, antibiotic):
    try:
        bacteria = str(bacteria).strip().lower()
        antibiotic = str(antibiotic).strip()

        b = le_bacteria.transform([bacteria])[0]
        a = le_antibiotic.transform([antibiotic])[0]

        result = model.predict([[b, a]])[0]

        if result == 1:
            return "Resistant"
        elif result == 0:
            return "Susceptible"
        else:
            return "Intermediate"

    except Exception as e:
        print("ERROR:", e)
        return "Invalid Input"


# SUGGEST FUNCTION (ADVANCED FEATURE)
def suggest_antibiotics(bacteria):
    antibiotics = [
        'AMX/AMP','AMC','CZ','FOX','CTX/CRO','IPM','GEN','AN',
        'Acide nalidixique','ofx','CIP','C','Co-trimoxazole',
        'Furanes','colistine'
    ]

    results = []

    for ab in antibiotics:
        try:
            b = le_bacteria.transform([bacteria])[0]
            a = le_antibiotic.transform([ab])[0]

            pred = model.predict([[b, a]])[0]

            if pred == 0:
                results.append(ab)

        except:
            continue

    return results