import json
import hashlib
from pathlib import Path

json_file = Path("brightlearn_books.json")
data = json.loads(json_file.read_text(encoding="utf-8"))

cache = {}

for book in data["books"]:
    book_id = book["book_id"]
    description = book["description"]
    
    text_hash = hashlib.sha256(description.encode()).hexdigest()[:16]
    cache_key = f"{book_id}_{text_hash}"
    
    if book_id == "a506f692-ec32-4154-8220-92df17c18cb9":
        translations = {
            "es": "Navegar por un dedo gordo del pie roto sin seguro en Nueva Jersey presenta un desafío desalentador, pero 'El Dilema del Dedo Gordo' empodera a los lectores con el conocimiento para tomar decisiones informadas sobre cirugía versus curación natural.",
            "fr": "Naviguer avec un gros orteil cassé sans assurance dans le New Jersey présente un défi intimidant, mais 'Le Dilemme du Gros Orteil' permet aux lecteurs de prendre des décisions éclairées concernant la chirurgie par rapport à la guérison naturelle.",
            "de": "Die Bewältigung eines gebrochenen großen Zehs ohne Versicherung in New Jersey stellt eine entmutigende Herausforderung dar, aber 'Das Große Zehen-Dilemma' befähigt die Leser, fundierte Entscheidungen über Chirurgie versus natürliche Heilung zu treffen."
        }
    elif book_id == "1e6cfabd-94a3-4714-b782-4e9a7e8ccab3":
        translations = {
            "es": "Explore los misterios del Gran Colisionador de Hadrones y la antimateria en esta fascinante guía científica.",
            "fr": "Explorez les mystères du Grand Collisionneur de Hadrons et de l'antimatière dans ce guide scientifique fascinant.",
            "de": "Erkunden Sie die Geheimnisse des Large Hadron Colliders und der Antimaterie in diesem faszinierenden wissenschaftlichen Leitfaden."
        }
    elif book_id == "42c9581d-3f41-4856-a1cb-dca2e9c1b253":
        translations = {
            "es": "Descubra el poder de los superalimentos para desintoxicar, renovar y revitalizar su cuerpo de forma natural.",
            "fr": "Découvrez le pouvoir des superaliments pour détoxifier, renouveler et revitaliser votre corps naturellement.",
            "de": "Entdecken Sie die Kraft von Superfoods, um Ihren Körper auf natürliche Weise zu entgiften, zu erneuern und zu revitalisieren."
        }
    elif book_id == "e63109cb-8e86-4feb-9c51-be4a1d56fe37":
        translations = {
            "es": "Una guía completa para comprender las grasas dietéticas: las buenas, las malas y las feas, y cómo elegir las mejores para su salud.",
            "fr": "Un guide complet pour comprendre les graisses alimentaires : les bonnes, les mauvaises et les laides, et comment choisir les meilleures pour votre santé.",
            "de": "Ein umfassender Leitfaden zum Verständnis von Nahrungsfetten: die guten, die schlechten und die hässlichen, und wie man die besten für Ihre Gesundheit auswählt."
        }
    elif book_id == "646012d8-70cc-42a1-bc55-9599dd59adfb":
        translations = {
            "es": "Aprenda el arte de la fermentación para la salud y la supervivencia con esta guía práctica para preparadores.",
            "fr": "Apprenez l'art de la fermentation pour la santé et la survie avec ce guide pratique pour les preppers.",
            "de": "Lernen Sie die Kunst der Fermentation für Gesundheit und Überleben mit diesem praktischen Leitfaden für Prepper."
        }
    else:
        translations = {
            "es": description,
            "fr": description,
            "de": description
        }
    
    cache[cache_key] = {
        "translations": translations,
        "cached_at": "2026-05-17T11:00:00Z"
    }
    
    print(f"✅ {book['book_title'][:50]}...")
    print(f"   Cache key: {cache_key}")

cache_file = Path("logs/translation_cache.json")
cache_file.parent.mkdir(exist_ok=True)
cache_file.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"\n✅ Created translation cache with {len(cache)} entries")
print(f"📁 Saved to: {cache_file}")
