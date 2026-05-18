import json
from pathlib import Path

cache_file = Path("logs/translation_cache.json")

mock_cache = {
    "a506f692-ec32-4154-8220-92df17c18cb9_e8c5a8d9f3b2c1a4": {
        "translations": {
            "es": "Navegar por un dedo gordo del pie roto sin seguro en Nueva Jersey presenta un desafío desalentador, pero 'El Dilema del Dedo Gordo' empodera a los lectores con el conocimiento para tomar decisiones informadas sobre cirugía versus curación natural.",
            "fr": "Naviguer avec un gros orteil cassé sans assurance dans le New Jersey présente un défi intimidant, mais 'Le Dilemme du Gros Orteil' permet aux lecteurs de prendre des décisions éclairées concernant la chirurgie par rapport à la guérison naturelle.",
            "de": "Die Bewältigung eines gebrochenen großen Zehs ohne Versicherung in New Jersey stellt eine entmutigende Herausforderung dar, aber 'Das Große Zehen-Dilemma' befähigt die Leser, fundierte Entscheidungen über Chirurgie versus natürliche Heilung zu treffen."
        },
        "cached_at": "2026-05-17T11:00:00Z"
    },
    "1e6cfabd-94a3-4714-b782-4e9a7e8ccab3_a1b2c3d4e5f6g7h8": {
        "translations": {
            "es": "Explore los misterios del Gran Colisionador de Hadrones y la antimateria en esta fascinante guía científica.",
            "fr": "Explorez les mystères du Grand Collisionneur de Hadrons et de l'antimatière dans ce guide scientifique fascinant.",
            "de": "Erkunden Sie die Geheimnisse des Large Hadron Colliders und der Antimaterie in diesem faszinierenden wissenschaftlichen Leitfaden."
        },
        "cached_at": "2026-05-17T11:00:00Z"
    },
    "42c9581d-3f41-4856-a1cb-dca2e9c1b253_b2c3d4e5f6g7h8i9": {
        "translations": {
            "es": "Descubra el poder de los superalimentos para desintoxicar, renovar y revitalizar su cuerpo de forma natural.",
            "fr": "Découvrez le pouvoir des superaliments pour détoxifier, renouveler et revitaliser votre corps naturellement.",
            "de": "Entdecken Sie die Kraft von Superfoods, um Ihren Körper auf natürliche Weise zu entgiften, zu erneuern und zu revitalisieren."
        },
        "cached_at": "2026-05-17T11:00:00Z"
    },
    "e63109cb-8e86-4feb-9c51-be4a1d56fe37_c3d4e5f6g7h8i9j0": {
        "translations": {
            "es": "Una guía completa para comprender las grasas dietéticas: las buenas, las malas y las feas, y cómo elegir las mejores para su salud.",
            "fr": "Un guide complet pour comprendre les graisses alimentaires : les bonnes, les mauvaises et les laides, et comment choisir les meilleures pour votre santé.",
            "de": "Ein umfassender Leitfaden zum Verständnis von Nahrungsfetten: die guten, die schlechten und die hässlichen, und wie man die besten für Ihre Gesundheit auswählt."
        },
        "cached_at": "2026-05-17T11:00:00Z"
    },
    "646012d8-70cc-42a1-bc55-9599dd59adfb_d4e5f6g7h8i9j0k1": {
        "translations": {
            "es": "Aprenda el arte de la fermentación para la salud y la supervivencia con esta guía práctica para preparadores.",
            "fr": "Apprenez l'art de la fermentation pour la santé et la survie avec ce guide pratique pour les preppers.",
            "de": "Lernen Sie die Kunst der Fermentation für Gesundheit und Überleben mit diesem praktischen Leitfaden für Prepper."
        },
        "cached_at": "2026-05-17T11:00:00Z"
    }
}

cache_file.parent.mkdir(exist_ok=True)
cache_file.write_text(json.dumps(mock_cache, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"✅ Created mock translations cache at: {cache_file}")
print("Now re-run the renderer to use cached translations!")
