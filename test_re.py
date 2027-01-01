import re

import distro

texte = "Je programme en html, c'est chouette de programmer en html"

# Extraire tous les nombres
# nombres = re.findall(r"\d+(?:,\d+)?", texte)
# print(nombres)
print(texte)
# Remplacer un motif avec un groupe capturé
masque = re.sub(r"html", r"Python", texte)
print(masque)

print("Distribution Linux:", distro.name(pretty=True))
print("Version:", distro.version(pretty=True, best=True))
