from django.db import models
from django.utils import timezone


class Contact(models.Model):
    CONTRACT_TYPES = [
        ('residencial', 'Residencial'),
        ('comercial', 'Comercial'),
        ('industrial', 'Industrial'),
        ('otro', 'Otro'),
    ]
    
    name = models.CharField("Nombre", max_length=100)
    email = models.EmailField("Correo Electrónico", max_length=100)
    subject = models.CharField("Asunto", max_length=200)
    contract_type = models.CharField("Tipo de Contrato", max_length=20, choices=CONTRACT_TYPES)
    document = models.FileField("Documento", upload_to='documents/', blank=True, null=True)
    message = models.TextField("Mensaje")
    created_date = models.DateTimeField("Fecha de Creación", default=timezone.now)
    
    def __str__(self):
        return f"{self.name} - {self.subject} ({self.contract_type})"
    
    class Meta:
        verbose_name = "Contacto"
        verbose_name_plural = "Contactos"

