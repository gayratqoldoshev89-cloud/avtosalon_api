from django.db import models


class Avtosalon(models.Model):
    nomi = models.CharField(max_length=150)
    manzil = models.CharField(max_length=255)
    telefon = models.CharField(max_length=30)

    def __str__(self):
        return self.nomi


class Transport(models.Model):
    avtosalon = models.ForeignKey(
        Avtosalon,
        on_delete=models.CASCADE,
        related_name="transportlar"
    )
    rusumi = models.CharField(max_length=120)
    rangi = models.CharField(max_length=50)
    narxi = models.DecimalField(max_digits=12, decimal_places=2)
    yili = models.IntegerField()

    def __str__(self):
        return f"{self.rusumi} ({self.yili})"