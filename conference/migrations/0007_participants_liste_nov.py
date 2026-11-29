"""Nouvelle liste (Liste_participants_M2ISDA_2027-1.xlsx) : ajout des quatre personnes qui manquaient.
Pour Arafa Annour Abakar, l'établissement (« À préciser » dans le fichier) est l'Université de N’Djamena, au Tchad,
comme l'a indiqué l'organisateur. Les statuts ne figurant pas dans le fichier, les nouveaux venus sont « Participant »."""
from django.db import migrations
from django.utils import timezone

# (nom affiché, établissement, établissement en anglais, pays)
NOUVEAUX = [
    ("Arafa Annour Abakar", "Université de N’Djamena", "University of N’Djamena", "TD"),
    ("Hodo Abdikarim", "Université Amoud", "Amoud University", "SO"),
    ("Omer Mohamed Egeh", "Pan African University (PAUSTI)", "Pan African University (PAUSTI)", "KE"),
    ("Omer Adam Farih", "Université Amoud", "Amoud University", "SO"),
]


def add_people(apps, schema_editor):
    Participant = apps.get_model("conference", "Participant")
    now = timezone.now()
    have = set(Participant.objects.values_list("name", flat=True))
    Participant.objects.bulk_create([
        Participant(name=n, institution=i, institution_en=e, country=c, role="participant", created_at=now, updated_at=now)
        for n, i, e, c in NOUVEAUX if n not in have
    ])


class Migration(migrations.Migration):
    dependencies = [("conference", "0006_participants_dpcr")]
    operations = [migrations.RunPython(add_people, migrations.RunPython.noop)]
