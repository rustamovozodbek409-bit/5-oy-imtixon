from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    birth_date = models.DateField()
        
    def __str__(self):
        return self.name

    class Meta:
            verbose_name = "Muallif"
            verbose_name_plural = "Mualliflar"
        
class Record(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_time = models.DateTimeField( auto_now_add=True)
    mood_time = models.TimeField()
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name="records"
    )
        
    def __str__(self):
        return self.title

    class Meta:
        ordering = [ '-created_time' ]
        verbose_name = "Yozuv"
        verbose_name_plural = "Yozuvlar"
