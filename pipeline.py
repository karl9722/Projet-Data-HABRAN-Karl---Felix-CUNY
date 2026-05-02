import pandas as pd
import io
import hashlib
from datetime import datetime
import sys

def chargement():
    donnees_brutes = sys.stdin.read()
    
    if not donnees_brutes:
        return None

    lignes = donnees_brutes.splitlines()

    lignes_propres = [lignes[0].strip()]
    for ligne in lignes[1:]:
        l = ligne.strip()
        if l.startswith('"') and l.endswith('"'):
            l = l[1:-1]
        l = l.replace('""', '"')
        lignes_propres.append(l)
    
    return pd.read_csv(io.StringIO("\n".join(lignes_propres)), sep=',', quotechar='"')

def nettoyage(df):
    # correction ici des accents et des valeurs manqaunte selon type de la colonne
    corrections = {'Ã©': 'e', 'Ã‚': 'A', 'Ã': 'e', 'Prénom': 'Prenom', 'Âge': 'Age'}
    for faux, vrai in corrections.items():
        df.columns = [c.replace(faux, vrai) for c in df.columns]
    df = df.replace(corrections, regex=True)
    df = df.drop_duplicates()
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna('Inconnu')
    return df

def correction(df):
    # on corrige possible incohérences dans les colonnes
    df.loc[(df['FrequenceAchatMensuel'] == 0) & (df['NombreAchats'] > 0), 'FrequenceAchatMensuel'] = 1
    df['MontantTotalRembourse'] = df[['MontantTotalRembourse', 'MontantTotalAchats']].min(axis=1)
    df['NombreRemboursements'] = df[['NombreRemboursements', 'NombreAchats']].min(axis=1)
    return df

def ajout(df):
    # on rajoute les colonnes qui pourront etre utile pour Power BI
    df['DernierAchat'] = pd.to_datetime(df['DernierAchat'], errors='coerce')
    df['Plus5Achats'] = df['FrequenceAchatMensuel'] > 5
    df['TauxRetour'] = (df['NombreRemboursements'] / df['NombreAchats'].replace(0, 1)) * 100
    df['MoisAchat'] = df['DernierAchat'].dt.month_name()
    df['Groupe'] = pd.qcut(df['MontantTotalAchats'], q=3, labels=['Petit', 'Moyen', 'Gros Client'])
    df['TrancheAge'] = pd.cut(df['Age'], bins=[0, 18, 30, 45, 60, 120], labels=['<18', '18-30', '31-45', '46-60', '60+'])
    return df

def anonymisation(df):
    # on anonymise ce qui faut garder mais est sensible et on supprime ce qui n'a aps vraiment d'interet
    SALT = "CleHashage"
    def hacher(val):
        if val == 'Inconnu': return val
        return hashlib.sha256((str(val) + SALT).encode()).hexdigest()
    df['Email'] = df['Email'].apply(hacher)
    df['Nom'] = df['Nom'].apply(hacher)

    cols_suppr = ['Prenom', 'Telephone', 'Adresse', 'NumeroCarteCredit', 'DateExpirationCarte', 'DateNaissance', 'Age', 'ProduitPrefere']
    return df.drop(columns=cols_suppr)

if __name__ == "__main__":
    df = chargement()
    
    if df is not None:
        df = nettoyage(df)
        df = correction(df)
        df = ajout(df)
        df = anonymisation(df)
        df.to_csv(sys.stdout, index=False, sep=',', encoding='utf-8')