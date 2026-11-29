"""Joseph Ngatchou-Wandji devient conférencier invité (il figure déjà dans la liste des participants)."""
from django.db import migrations
from django.utils import timezone


def make_invited(apps, schema_editor):
    Participant = apps.get_model("conference", "Participant")
    now = timezone.now()
    if not Participant.objects.filter(name="Joseph Ngatchou-Wandji").exists():
        Participant.objects.create(name="Joseph Ngatchou-Wandji", institution="Université de Lorraine",
                                   institution_en="University of Lorraine", country="FR", role="invite",
                                   created_at=now, updated_at=now)
    else:
        Participant.objects.filter(name="Joseph Ngatchou-Wandji", role="participant").update(role="invite", updated_at=now)


class Migration(migrations.Migration):
    dependencies = [("conference", "0007_participants_liste_nov")]
    operations = [migrations.RunPython(make_invited, migrations.RunPython.noop)]
