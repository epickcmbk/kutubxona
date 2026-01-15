from django.shortcuts import render, get_object_or_404
from apps.models import Kitob, Janr, Muallif


def kitoblar_royxati(request):
    kitoblar = Kitob.objects.select_related('janr', 'muallif')
    return render(request, 'index.html', {'kitoblar': kitoblar})


def kitob_detail(request, id):
    kitob = get_object_or_404(Kitob, id=id)
    return render(request, 'book.html', {'kitob': kitob})


def janr_boyicha_kitoblar(request, janr_id):
    janr = get_object_or_404(Janr, id=janr_id)
    kitoblar = Kitob.objects.filter(janr=janr)
    return render(request, 'index.html', {'kitoblar': kitoblar})


def muallif_kitoblari(request, muallif_id):
    muallif = get_object_or_404(Muallif, id=muallif_id)
    kitoblar = Kitob.objects.filter(muallif=muallif)
    return render(request, 'index.html', {'kitoblar': kitoblar})
