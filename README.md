
<div align="center">

# ⭐ Star Classifier

**Classify stars into main sequence, giant, supergiant, or white dwarf using only colour and brightness**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)

</div>

---

## ✨ Overview

This project uses the HYG star database to predict the type of a star from two numbers: its **colour index (B-V)** and its **absolute magnitude** (brightness). These two values are the axes of the Hertzsprung-Russell diagram.

> 🎯 **Best model:** KNN with **85.86%** accuracy, compared to a baseline of **55.55%**.

---

## 📊 Results

| 🤖 Model | 🎯 Accuracy |
|:--|:--:|
| Baseline (always "main sequence") | 55.55% |
| Logistic Regression | 85.29% |
| **KNN (k=5)** ⭐ | **85.86%** |

### Per-class performance (KNN)

| Group | Precision | Recall | F1-score | Test samples |
|:--|:--:|:--:|:--:|:--:|
| Main sequence | 0.87 | 0.92 | 0.90 | 6233 |
| Supergiant | 0.62 | 0.31 | 0.41 | 447 |
| White dwarf | 1.00 | 0.97 | 0.98 | 32 |

> ⚠️ **Known weakness:** Supergiants are hard to detect. The model finds only 31% of them, because their colour and brightness overlap with giants.

---

## 🧠 How It Works

```
📥 Load HYG data  →  🏷️ Label stars from spectral type  →  ✂️ Split (80% train / 20% test)
      ↓
📏 Scale features  →  🏋️ Train Logistic Regression and KNN  →  📈 Compare with baseline
```

**Labeling rules** (from the `spect` column, for example `G8III`):
- Starts with `D` → white dwarf
- Contains `III` → giant
- Contains `I` (supergiant code) → supergiant
- Contains `V` → main sequence
- Anything else is skipped, so the model is trained only on stars with a known group.

---

## 🚀 Getting Started

```bash
git clone https://github.com/sanyamtyagi229/star-classifier.git
cd star-classifier
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Download `hyg_v38_csv.gz` from the [HYG Database](https://github.com/astronexus/HYG-Database) and place it in the project folder. Then run:

```bash
python star.py
```

---

## 📚 What I Learned

- ✅ Turning messy text labels (like `M0V:` or `G8/K0III/IV`) into clean categories
- ✅ Why a baseline is needed to judge accuracy
- ✅ Why `stratify` keeps small groups in the test set
- ✅ Reading a classification report: precision, recall, and F1
- ✅ Why `class_weight="balanced"` can hurt precision, even when it helps recall
- ✅ Using the macro average to judge models fairly when groups are unequal

---

## 🔮 Future Improvements

- [ ] Add more features, such as temperature or distance, to separate supergiants from giants
- [ ] Try Random Forest or Gradient Boosting
- [ ] Build a simple web page where users enter colour and brightness

---

<div align="center">

⭐ **If you found this helpful, give it a star!** ⭐

Made with 💙 by [Sanyam Tyagi](https://github.com/sanyamtyagi229)

</div>
=======
<div align="center">

# ⭐ Star Classifier

**Classify stars into main sequence, giant, supergiant, or white dwarf using only colour and brightness**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)

</div>

---

## ✨ Overview

This project uses the HYG star database to predict the type of a star from two numbers: its **colour index (B-V)** and its **absolute magnitude** (brightness). These two values are the axes of the Hertzsprung-Russell diagram.

> 🎯 **Best model:** KNN with **85.86%** accuracy, compared to a baseline of **55.55%**.

---

## 📊 Results

| 🤖 Model | 🎯 Accuracy |
|:--|:--:|
| Baseline (always "main sequence") | 55.55% |
| Logistic Regression | 85.29% |
| **KNN (k=5)** ⭐ | **85.86%** |

### Per-class performance (KNN)

| Group | Precision | Recall | F1-score | Test samples |
|:--|:--:|:--:|:--:|:--:|
| Main sequence | 0.87 | 0.92 | 0.90 | 6233 |
| Supergiant | 0.62 | 0.31 | 0.41 | 447 |
| White dwarf | 1.00 | 0.97 | 0.98 | 32 |

> ⚠️ **Known weakness:** Supergiants are hard to detect. The model finds only 31% of them, because their colour and brightness overlap with giants.

---

## 🧠 How It Works

```
📥 Load HYG data  →  🏷️ Label stars from spectral type  →  ✂️ Split (80% train / 20% test)
      ↓
📏 Scale features  →  🏋️ Train Logistic Regression and KNN  →  📈 Compare with baseline
```

**Labeling rules** (from the `spect` column, for example `G8III`):
- Starts with `D` → white dwarf
- Contains `III` → giant
- Contains `I` (supergiant code) → supergiant
- Contains `V` → main sequence
- Anything else is skipped, so the model is trained only on stars with a known group.

---

## 🚀 Getting Started

```bash
git clone https://github.com/sanyamtyagi229/star-classifier.git
cd star-classifier
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Download `hyg_v38_csv.gz` from the [HYG Database](https://github.com/astronexus/HYG-Database) and place it in the project folder. Then run:

```bash
python star.py
```

---

## 📚 What I Learned

- ✅ Turning messy text labels (like `M0V:` or `G8/K0III/IV`) into clean categories
- ✅ Why a baseline is needed to judge accuracy
- ✅ Why `stratify` keeps small groups in the test set
- ✅ Reading a classification report: precision, recall, and F1
- ✅ Why `class_weight="balanced"` can hurt precision, even when it helps recall
- ✅ Using the macro average to judge models fairly when groups are unequal

---

## 🔮 Future Improvements

- [ ] Add more features, such as temperature or distance, to separate supergiants from giants
- [ ] Try Random Forest or Gradient Boosting
- [ ] Build a simple web page where users enter colour and brightness

---

<div align="center">

⭐ **If you found this helpful, give it a star!** ⭐

Made with 💙 by [Sanyam Tyagi](https://github.com/sanyamtyagi229)

</div>
>>>>>>> b4c48ba (Add prediction function, README usage, and HR diagram)
