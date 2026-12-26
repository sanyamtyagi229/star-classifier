import re
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

stars = pd.read_csv("hyg_v38.csv.gz", compression="gzip", low_memory=False)
stars = stars.dropna(subset=["spect", "absmag", "ci"])

def get_group(s):
    s = str(s)
    if s.startswith("D"):
        return "white dwarf"
    if "III" in s:
        return "giant"
    if re.search(r"I(a|ab|b)?($|[^IV])", s) and "V" not in s:
        return "supergiant"
    if "V" in s:
        return "main sequence"
    return None

stars["group"] = stars["spect"].apply(get_group)
labeled = stars.dropna(subset=["group"])

# HR diagram
plt.figure(figsize=(7, 7))
for g in ["main sequence", "giant", "supergiant", "white dwarf"]:
    subset = labeled[labeled["group"] == g]
    plt.scatter(subset["ci"], subset["absmag"], s=1, label=g)
plt.gca().invert_yaxis()
plt.xlabel("Colour index (B-V)")
plt.ylabel("Absolute magnitude")
plt.title("Hertzsprung-Russell diagram (HYG data)")
plt.legend(markerscale=10)
plt.savefig("hr_diagram.png", dpi=150)
plt.show()

X = labeled[["ci", "absmag"]]
y = labeled["group"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

baseline_pred = ["main sequence"] * len(y_test)
print("Baseline accuracy:", round(accuracy_score(y_test, baseline_pred) * 100, 2), "%")

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

lr = LogisticRegression(max_iter=1000)
lr.fit(X_train_s, y_train)
lr_pred = lr.predict(X_test_s)
print("Logistic accuracy:", round(accuracy_score(y_test, lr_pred) * 100, 2), "%")

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_s, y_train)
knn_pred = knn.predict(X_test_s)
print("KNN accuracy:", round(accuracy_score(y_test, knn_pred) * 100, 2), "%")

print("\nKNN report:")
print(classification_report(y_test, knn_pred))
def predict_star(ci, absmag):
    new_star = pd.DataFrame([{"ci": ci, "absmag": absmag}])
    new_star_s = scaler.transform(new_star)
    group = knn.predict(new_star_s)[0]
    probs = knn.predict_proba(new_star_s)[0]
    print(f"\nColour: {ci}, Brightness: {absmag}")
    print("Predicted group:", group)
    for name, p in zip(knn.classes_, probs):
        print(f"  {name}: {p * 100:.0f}%")

predict_star(0.656, 4.85)   # Sun: should be main sequence
predict_star(1.5, -5.0)     # red, bright: should be giant or supergiant
predict_star(0.0, 10.0)     # blue-white, faint: should be white dwarf