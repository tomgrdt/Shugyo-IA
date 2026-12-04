cas: list[dict] = [
    {"id": 1, "categorie": "rag", "score": 0.9, "tags": ["rgpd", "droit"]},
    {"id": 2, "categorie": "agents", "score": 0.4, "tags": ["mcp"]},
    {"id": 3, "categorie": "rag", "score": 0.6, "tags": ["rgpd"]},
    {"id": 4, "categorie": "securite", "score": 0.8, "tags": ["owasp", "rgpd"]},
    {"id": 5, "categorie": "agents", "score": 0.7, "tags": []},
]

# 1. Les id des cas dont le score est au moins 0.7
reussis = [x.get("id", 0) for x in cas if x.get("score", 0)>=0.7]
assert reussis == [1, 4, 5]
print("Exercice 1 OK")

# 2. Le score moyen, arrondi à 2 décimales
scores : list[float] = [x.get("score", 0) for x in cas]
moyenne = round(sum(scores) / len(scores),2)
assert moyenne == 0.68
print("Exercice 2 OK")

# 3. Le nombre de cas par catégorie
hashset : set = {}
for c in cas:
     nom = c.get("categorie", "")
     nb = hashset.get(nom)
     if nb is None:
          nb = 1
     else:
          nb += 1
     hashset[nom] = nb
par_categorie = hashset
assert par_categorie == {"rag": 2, "agents": 2, "securite": 1}
print("Exercice 3 OK")

# 4. Les tags uniques, par ordre alphabétique
listTags : list[str] = [x.get("tags", 0) for x in cas]
eachTags : list[str] = []
for c in listTags :
     for t in c :
          if t not in eachTags:
            eachTags.append(t)
tags = sorted(eachTags)
assert tags == ["droit", "mcp", "owasp", "rgpd"]
print("Exercice 4 OK")

# 5. Les id triés du meilleur score au moins bon
scores : list[float] = sorted([x.get("score", 0) for x in cas], reverse=True)
idListe : list[int]=[]
i : int = 0
while i < len(scores):
    for c in cas:
        if c.get("score", 0) == scores[i]:
            idListe.append(c.get("id", 0))
    i += 1
classement = idListe
assert classement == [1, 4, 5, 3, 2]
print("Exercice 5 OK")