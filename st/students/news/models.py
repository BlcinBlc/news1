from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=75, unique=True, verbose_name="Nomi")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Kategoriya "
        verbose_name_plural = "Kategoriyalar"
        ordering = ["-name"]


class News(models.Model):
    title = models.CharField(max_length=255, verbose_name="Maqola nomi")
    description = models.TextField(null=True, blank=True, verbose_name="Matni")
    image = models.ImageField(upload_to="images/", null=True, blank=True, verbose_name="Rasmi")
    video = models.FileField(upload_to="videos/", null=True, blank=True, verbose_name="Videosi")
    views = models.IntegerField(default=0, verbose_name="Ko'rishlar soni")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqti")
    updated = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqti")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategoriya")
    published = models.BooleanField(default=True, verbose_name="Saytga chiqarish",
                                    help_text="Belgilasangiz saytga chiqadi!")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Yangilik "
        verbose_name_plural = "Yangiliklar"
        ordering = ["-created"]


class Comment(models.Model):
    text = models.CharField(max_length=500, verbose_name="Matni")
    news = models.ForeignKey(News, on_delete=models.CASCADE, verbose_name="Maqola")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.text[:20]}"

    class Meta:
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"