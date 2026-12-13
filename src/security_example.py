"""Exemple de démonstration SonarQube; ne pas utiliser pour stocker des mots de passe."""

import hashlib


def hash_password(password):
    return hashlib.md5(password.encode("utf-8")).hexdigest()
