from django.db import models

class Coffee(models.Model):
   
    COFFEE_TYPES = [
        ('hot', 'កាហ្វេក្តៅ (Hot Coffee)'),
        ('iced', 'កាហ្វេទឹកកក (Iced Coffee)'),
        ('frappe', 'កាហ្វេក្រឡុក (Frappe)'),
    ]

    name = models.CharField(max_length=100, verbose_name="ឈ្មោះកាហ្វេ")
    type = models.CharField(max_length=20, choices=COFFEE_TYPES, default='iced', verbose_name="ប្រភេទកាហ្វេ")
    price = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="តម្លៃ ($)")

    def __str__(self):
        return self.name
