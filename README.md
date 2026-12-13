# SonarQube CI TP

Projet Python d'exercice : tests Pytest, couverture et analyse SonarQube Cloud via GitHub Actions.

## Démarrage local

```powershell
python -m pip install -r requirements.txt
python -m pytest -v
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
```

Avant l'analyse SonarQube, remplacer les identifiants d'exemple dans `sonar-project.properties` et configurer `SONAR_TOKEN` dans les secrets GitHub Actions.
