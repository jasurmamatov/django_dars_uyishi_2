from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    sarlavha = models.CharField(max_length=200)
    matn = models.TextField()
    muallif = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name='postlar'
)
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    yangilangan_sana = models.DateTimeField(auto_now=True)
    nashr_etilgan = models.BooleanField(default=True)
    korildi = models.IntegerField(default=0)
    likes = models.ManyToManyField(
        User,
        related_name='liked_posts',
        blank=True
    )

    def like_count(self):
        return self.likes.count()
    def __str__(self):
        return self.sarlavha


class Izoh(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='izohlar'
    )
    muallif = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    matn = models.TextField()
    yaratilgan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.muallif.username}: {self.matn[:30]}"