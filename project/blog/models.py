from django.db import models

class TextEntry(models.Model):
    text = models.TextField(max_length=300, verbose_name="Текст")
    ctreate_at = models.DateField()

