from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse


def carte_visite(request):
    return render(request, "carte.html")


def telecharger_contact(request):

    vcard = """BEGIN:VCARD
VERSION:3.0
FN:Mireille BOLI-BISSOUMA
N:BOLI-BISSOUMA;Mireille;;;
ORG:Elite Buro
TITLE:Managing Director
TEL;TYPE=CELL:+2250789428715
TEL;TYPE=WORK:+2250141136717
EMAIL:mbissouma@eliteburo.com
URL:https://eliteburo.com
ADR:;;Cocody Riviera Palmeraie;Abidjan;;;Côte d'Ivoire
END:VCARD
"""

    response = HttpResponse(vcard, content_type="text/vcard")

    response["Content-Disposition"] = 'attachment; filename="EliteBuro.vcf"'

    return response