data = [
    {
        "image": "imgdata/news_1795091231.png",
        "click": True,
        "feel": "images/good.png",
        "date": "19/11/2026",
        "title": "Avancement de l'application",
        "description": "Test de changement",
        "id": "0"
    },
    {
        "image": "images/no_image.png",
        "click": False,
        "feel": "images/neutral.png",
        "date": "11/11/2026",
        "title": "Un autre test",
        "description": "Ceci est un test de vérification",
        "id": "1"
    }
]

index = 26


print(index)

print(data.index(i for i in data if i.get("id") == "1"))
