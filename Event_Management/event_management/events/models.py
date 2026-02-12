from django.db import models

class EventBooking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    event_date = models.DateField()
    details = models.TextField()
    venue = models.CharField(max_length=100, default="")   # Default value for venue
    budget = models.CharField(max_length=50, default="")   # Default value for budget

    def __str__(self):
        return self.name + " - " + str(self.event_date)
