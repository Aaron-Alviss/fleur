# FlowerScan AI

Application web moderne pour détecter les maladies des fleurs et des plantes à partir d’une image.

## Structure du projet

- `index.html` – interface utilisateur principale
- `style.css` – style moderne et responsive
- `script.js` – logique front-end, webcam, upload et appels API
- `app.py` – backend Flask et API de détection
- `uploads/` – dossier pour stocker les images uploadées
- `model/` – dossier pour le modèle TensorFlow/Keras
- `requirements.txt` – dépendances Python
- `scan_history.json` – historique des scans

## Installation

1. Installer Python 3.11+ depuis https://www.python.org/downloads/
2. Ouvrir un terminal dans le dossier du projet `c:\xampp\htdocs\maladieplantes`
3. Créer un environnement virtuel (optionnel mais recommandé) :

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

4. Installer les dépendances :

```powershell
pip install -r requirements.txt
```

5. Lancer l’application Flask :

```powershell
python app.py
```

6. Ouvrir le navigateur et aller sur : `http://127.0.0.1:5000`

## Entraînement du modèle IA

Le fichier `model/flower_scan_model.py` contient un modèle Keras prêt à être entraîné.

### Exemple d’entraînement

1. Préparer un jeu de données avec les classes suivantes :
   - `Fleur saine`
   - `Infection fongique`
   - `Taches noires`
   - `Feuilles jaunes`
   - `Pourriture`

2. Utiliser des images de Kaggle ou PlantVillage.
3. Charger les données avec `tf.keras.utils.image_dataset_from_directory`.
4. Entraîner le modèle :

```python
from model.flower_scan_model import build_model

model = build_model()
# Préparez train_dataset et val_dataset
model.fit(train_dataset, validation_data=val_dataset, epochs=20)
model.save_weights('model/flower_scan.h5')
```

5. Relancer `app.py`, l’application utilisera alors les poids enregistrés.

## Remarques

- L’application inclut un tableau de bord admin simple pour le suivi des scans.
- Le modèle de démonstration fonctionne comme base et peut être affiné avec un vrai dataset.
- Cette application n’est pas un substitut à une expertise agricole professionnelle.
