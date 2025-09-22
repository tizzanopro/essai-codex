"""Script de calcul du chiffre d'affaires total à partir d'un fichier CSV."""

from __future__ import annotations

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable

CHAMPS_REQUIS = {"produit", "quantite", "prix_unitaire"}


def verifier_champs(fieldnames: Iterable[str] | None) -> None:
    """Vérifie que les champs requis sont présents dans le fichier CSV."""
    if fieldnames is None:
        raise ValueError("Le fichier CSV doit contenir une ligne d'en-tête.")

    champs = set(fieldnames)
    champs_manquants = CHAMPS_REQUIS.difference(champs)
    if champs_manquants:
        champs_liste = ", ".join(sorted(champs_manquants))
        raise ValueError(
            "Le fichier CSV doit contenir les colonnes suivantes : "
            f"{champs_liste}."
        )


def calculer_chiffre_affaires(fichier_csv: str) -> Decimal:
    """Calcule le chiffre d'affaires total en lisant ``fichier_csv``."""
    chemin = Path(fichier_csv)
    if not chemin.is_file():
        raise FileNotFoundError(f"Fichier introuvable : {fichier_csv}")

    total = Decimal("0")
    with chemin.open(newline="", encoding="utf-8") as flux:
        lecteur = csv.DictReader(flux)
        verifier_champs(lecteur.fieldnames)

        for numero_ligne, ligne in enumerate(lecteur, start=2):
            try:
                quantite_str = ligne["quantite"]
                prix_unitaire_str = ligne["prix_unitaire"]
            except KeyError as exc:  # pragma: no cover - DictReader assure les clés
                raise ValueError(
                    "Le fichier CSV doit contenir les colonnes 'quantite' et "
                    "'prix_unitaire'."
                ) from exc

            if quantite_str is None or prix_unitaire_str is None:
                raise ValueError(
                    "Les colonnes 'quantite' et 'prix_unitaire' ne doivent pas être vides."
                )

            try:
                quantite = Decimal(quantite_str)
            except InvalidOperation as exc:
                raise ValueError(
                    f"Valeur de quantité invalide à la ligne {numero_ligne} : "
                    f"{quantite_str!r}."
                ) from exc

            try:
                prix_unitaire = Decimal(prix_unitaire_str)
            except InvalidOperation as exc:
                raise ValueError(
                    f"Valeur de prix unitaire invalide à la ligne {numero_ligne} : "
                    f"{prix_unitaire_str!r}."
                ) from exc

            total += quantite * prix_unitaire

    return total


def main() -> None:
    total = calculer_chiffre_affaires("ventes.csv")
    print(f"Chiffre d'affaires total : {total:.2f}")


if __name__ == "__main__":
    main()
