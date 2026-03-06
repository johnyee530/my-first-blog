from django.db import models
from django.conf import settings
from django.utils import timezone

# Create your models here.
class Post(models.Model):
    # models.ForeignKey - this is a link to another model.
    author = models.ForeignKey (settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    text = models.TextField(),    # this is for long text without a limit.(for blog post content)
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        # This is exactly the publish method.
        # def means that this is a function/method and publish is the name of the method.
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        # Methods often return something.
        return self.title
    
