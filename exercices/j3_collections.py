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
