"""Nouveaux participants de la liste du 17 décembre 2026 (six personnes, dont la première venue de Guinée)."""
from django.db import migrations
from django.utils import timezone

# (nom affiché, établissement, établissement en anglais, pays)
NOUVEAUX = [
    ("Nadifo Ismail Ahmed", "INSPD — Ministère de la Santé", "INSPD — Ministry of Health", "DJ"),
    ("Abdourahman Djama Guedi", "INSPD — Ministère de la Santé", "INSPD — Ministry of Health", "DJ"),
    ("Abdirahman Elmi", "CERD", "CERD", "DJ"),
    ("Hamse", "Université de Hargeisa", "University of Hargeisa", "SO"),
    ("Hamda Jama Yousuf", "Université de Burao (ORCC)", "University of Burao (ORCC)", "SO"),
    ("Pierre Claver Yameogo", "Institut Supérieur de Technologie de Mamou", "Higher Institute of Technology of Mamou", "GN"),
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
    dependencies = [("conference", "0010_participant_instad")]
    operations = [migrations.RunPython(add_people, migrations.RunPython.noop)]
