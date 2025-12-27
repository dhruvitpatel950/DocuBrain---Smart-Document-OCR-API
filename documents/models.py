from django.db import models
import uuid

class Document(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    )

    id = models.UUIDField(primary_key=True,default=uuid.uuid4, editable=False)
    file = models.FileField(upload_to='uploads/%Y/%m/%d/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    raw_text = models.TextField(blank = True, null= True)
    structured_data = models.JSONField(blank=True,null = True)

    def __str__(self):
        return f"Doc {str(self.id)[:8]} - {self.status}"
     
