"""Liste mise à jour du 27 décembre 2026 : 53 nouveaux participants (Algérie, Tunisie, RD Congo, Côte d'Ivoire, Inde et Cameroun s'ajoutent).
Les établissements « à préciser » du fichier restent vides (affichés « — »)."""
from django.db import migrations
from django.utils import timezone

# (nom affiché, établissement, établissement en anglais, pays, second pays)
NOUVEAUX = [
    ('Kadira Abdi', 'Hôpital militaire de Djibouti', 'Djibouti Military Hospital', 'DJ', ''),
    ('Sahal Souleiman Abdi', 'Port de Djibouti', 'Port of Djibouti', 'DJ', ''),
    ('Yahyeh Abdourahman Abdi', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Khalid Abdi Nur', 'Université de Hargeisa', 'University of Hargeisa', 'SO', ''),
    ('Ahmed Omar Abdillahi', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Yahye Souleiman Abdillahi', 'Université de Balbala', 'University of Balbala', 'DJ', ''),
    ('Mohamed Abdilleh', 'Université Amoud', 'Amoud University', 'SO', ''),
    ('Abdoulfatah', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Aicha Osman Abdoulkader', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Djaltou Aboubaker Osman', 'MENSUR (CERD)', 'MENSUR (CERD)', 'DJ', ''),
    ('Soumeya Ahmed', 'Entrepreneure', 'Entrepreneur', 'DJ', ''),
    ('Ayan Ali', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Hamse Arab Ali', 'Université Amoud', 'Amoud University', 'SO', ''),
    ('Mohamed Ilyas Ali', 'IUTI', 'IUTI', 'DJ', ''),
    ('Nour Yacin Ali', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Abdi Mouss Atteyeh', 'Lycée Hodan 4', 'Hodan 4 High School', 'DJ', ''),
    ('Aswan Awale', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Abdelkabir Berka', 'Université Ibn Zohr Agadir', 'Ibn Zohr University, Agadir', 'MA', ''),
    ('Fatima Ezzahra Chokri', 'Université Hassan 1er Settat', 'Hassan 1st University, Settat', 'MA', ''),
    ('Isra Ahmed Daher', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Mohamed Mahamoud Djibril', 'Université de Djibouti / CHU de Djibouti', 'University of Djibouti / Djibouti University Hospital', 'DJ', ''),
    ('Asha Dorcas', 'Kin24 Télévision et Radio', 'Kin24 Television and Radio', 'CD', ''),
    ('Adoyta Djilani Ewad', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Galab Ali Galab', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Abdirahman Hassan Galinleh', 'Électricité de Djibouti (EDD)', 'Électricité de Djibouti (EDD)', 'DJ', ''),
    ('Ines Ghezaili', 'École nationale supérieure agronomique', 'National Higher School of Agronomy', 'DZ', ''),
    ('Hassan Loita Gouro', '', '', 'DJ', ''),
    ('Chouheb Mohamed Hachi', 'Air Djibouti', 'Air Djibouti', 'DJ', ''),
    ('Sara Hachid', 'USTHB', 'USTHB', 'DZ', ''),
    ('Abate Yacoub Houmed', 'Université de Djibouti / INSTAD', 'University of Djibouti / INSTAD', 'DJ', ''),
    ('Abdichakour Moussa Houssein', 'Djibouti eCampus', 'Djibouti eCampus', 'DJ', ''),
    ('Abdoulrazak Houssein', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Galado Houssein', '', '', 'DJ', ''),
    ('Houssein Hassan Houssein', '', '', 'DJ', ''),
    ('Samia Hzami', 'Université de Sfax', 'University of Sfax', 'TN', ''),
    ('Ahmed Kaissali Maagtire', 'Université Cheikh Anta Diop (UCAD)', 'Cheikh Anta Diop University (UCAD)', 'SN', 'DJ'),
    ('Kévin Samuel Legré', 'Université Félix Houphouët-Boigny', 'Félix Houphouët-Boigny University', 'CI', ''),
    ('Ahmed Fathi Mohamed', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Ibrahim Mohamed', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Nasser Mohamoud', 'Ministère des Affaires sociales et de la Solidarité', 'Ministry of Social Affairs and Solidarity', 'DJ', ''),
    ('Abobaker Ibrahim Moumin', 'Punjabi University, Patiala', 'Punjabi University, Patiala', 'IN', 'DJ'),
    ('Houssein Abdillahi Moustapha', 'Université de Dschang', 'University of Dschang', 'CM', 'DJ'),
    ('Abdikadar Farah Omar', '', '', 'DJ', ''),
    ('Adma Osman Omar', 'Hodan 2', 'Hodan 2', 'DJ', ''),
    ('Kaltoum Omar', 'Université de Tunis El Manar (ISI)', 'University of Tunis El Manar (ISI)', 'TN', 'DJ'),
    ('Nouha Riahi', 'École primaire privée', 'Private primary school', 'TN', ''),
    ('Basma Othman Said', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Fatouma Saleh Mohamed', 'CNSS', 'CNSS', 'DJ', ''),
    ('Fouad Nouh Sougal', 'CHU de Djibouti', 'Djibouti University Hospital (CHU)', 'DJ', ''),
    ('Miguil Mahamoud Walie', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Huguette Laure Wamba Makeng', 'FINISTECH', 'FINISTECH', 'CM', ''),
    ('Rahma Yahya', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
    ('Moustapha Ahmed Youssouf', 'Université de Djibouti', 'University of Djibouti', 'DJ', ''),
]


def add_people(apps, schema_editor):
    Participant = apps.get_model("conference", "Participant")
    now = timezone.now()
    have = set(Participant.objects.values_list("name", flat=True))
    Participant.objects.bulk_create([
        Participant(name=n, institution=i, institution_en=e, country=c, country2=c2, role="participant", created_at=now, updated_at=now)
        for n, i, e, c, c2 in NOUVEAUX if n not in have
    ])


class Migration(migrations.Migration):
    dependencies = [("conference", "0011_participants_liste_decembre")]
    operations = [migrations.RunPython(add_people, migrations.RunPython.noop)]
