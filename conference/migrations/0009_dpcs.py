"""Correction : l'organisme des deux responsables ajoutés par la migration 0006 est le DPCS (et non le DPCR)."""
from django.db import migrations
from django.utils import timezone


def fix_acronym(apps, schema_editor):
    Participant = apps.get_model("conference", "Participant")
    now = timezone.now()
    for p in Participant.objects.filter(institution__startswith="DPCR"):
        p.institution = "DPCS" + p.institution[len("DPCR"):]
        if p.institution_en.startswith("DPCR"):
            p.institution_en = "DPCS" + p.institution_en[len("DPCR"):]
        p.updated_at = now
        p.save(update_fields=["institution", "institution_en", "updated_at"])


class Migration(migrations.Migration):
    dependencies = [("conference", "0008_ngatchou_wandji_invite")]
    operations = [migrations.RunPython(fix_acronym, migrations.RunPython.noop)]
