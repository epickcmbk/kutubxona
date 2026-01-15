from django.urls import path
from django.contrib import admin
from django.urls import path
from .views import (
    kitoblar_royxati,
    kitob_detail,
    janr_boyicha_kitoblar,
    muallif_kitoblari
)

urlpatterns = [
    path('', kitoblar_royxati, name='kitoblar'),
    path('kitob/<int:id>/', kitob_detail, name='kitob_detail'),
    path('janr/<int:janr_id>/', janr_boyicha_kitoblar, name='janr_kitoblari'),
    path('muallif/<int:muallif_id>/', muallif_kitoblari, name='muallif_kitoblari'),
    path('admin/', admin.site.urls),
]
