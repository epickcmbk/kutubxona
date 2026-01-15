from django.db import models

# Create your models here.
# Class: Kitob, Janr

class Janr(models.Model):
    nomi = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"
        
    def __str__(self):  # __str__ ni vazifasi obyektni chiqarganda biz hohlagan ma'lumotni chiqarish
        return self.nomi
    
    
class Muallif(models.Model):
    ism_familiya = models.CharField(max_length=100)
    tugilgan_yil = models.DateField()
    olgan_yili = models.DateField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Muallif"
        verbose_name_plural = "Mualliflar"
        
    def __str__(self):  
        return self.ism_familiya
    
    
    
    
class Kitob(models.Model):
    nomi = models.CharField(max_length=100)
    rasmi = models.URLField()
    janr = models.ForeignKey(Janr, on_delete=models.CASCADE)
    muallif = models.ForeignKey(Muallif, on_delete=models.SET_NULL, null=True)
    qisqacha_tavsif = models.CharField(max_length=200)
    tavsif = models.TextField()
    nashr_sana = models.DateField(auto_now=True) # auto_now va auto_now_add
    davlati = models.CharField(max_length=50)
    betlari_soni = models.IntegerField()
    
    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
    
    def __str__(self):  
        return self.nomi
    