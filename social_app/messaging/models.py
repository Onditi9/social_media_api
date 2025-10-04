from django.db import models
from accounts.models import User

class Message(models.Model):
    sender = models.ForeignKey(User, related_name="sent_messages", on_delete=models.CASCADE, db_index=True)
    receiver = models.ForeignKey(User, related_name="received_messages", on_delete=models.CASCADE, db_index=True)
    content = models.TextField()
    read = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
