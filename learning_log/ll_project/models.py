from dataclasses import dataclass
from unittest import __dir__
from django.db import models

#create you models here
class Topic(models.Model):
    """A topic the user is learning about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of the model."""
        return self.text
    
# Create your models here.and add a new model called Entry. This model will represent something specific learned about a topic. It will have a foreign key to the Topic model, a text field for the entry, and a date_added field that automatically sets itself to the current date and time when the entry is created.
class Entry(models.Model):
    """Something specific learned about a topic."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a string representation of the model."""
        return self.text
    
    def add_elipses(self):
        """Return a string representation of the model."""
        if len(self.text) >= 50:
            return f"{self.text[:50]}..."
        else:
            return self.text

    def get_entries(self):
        """Return all entries for the topic."""
        return self.entry_set.all()


topics = Topic.objects.all()
for topic in topics:
    print(topic.id, topic.text, topic.date_added)

# 1 Chess - output
# 3 Rock Climbing - output

t = Topic.objects.get(id=1)
t.entry_set.all()
print(t.text)
print(t.date_added)
