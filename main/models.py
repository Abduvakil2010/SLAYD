# C:\Users\user\ish\main\models.py

from django.db import models


class BoshSahifaQismi(models.Model):
    sarlavha = models.CharField(max_length=200, verbose_name="Sarlavha")
    quyi_matn = models.TextField(verbose_name="Quyi matn")
    kontent_rasm = models.ImageField(upload_to='bosh_sahifa/', verbose_name="Fon rasmi")

    class Meta:
        verbose_name = "Bosh sahifa qismi"
        verbose_name_plural = "Bosh sahifa qismlari"

    def __str__(self):
        return self.sarlavha


class Portfolio(models.Model):
    nomi = models.CharField(
        max_length=200,
        verbose_name="Loyiha nomi"
    )
    tavsif = models.TextField(
        verbose_name="Loyiha tavsifi"
    )
    rasm = models.ImageField(
        upload_to='portfolio/',
        verbose_name="Loyiha rasmi"
    )
    link = models.URLField(
        blank=True,
        null=True,
        verbose_name="Havola (link)"
    )

    class Meta:
        verbose_name = "Portfolio"
        verbose_name_plural = "Portfoliolar"

    def __str__(self):
        return self.nomi