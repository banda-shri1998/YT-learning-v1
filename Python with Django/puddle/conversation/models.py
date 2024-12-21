from django.contrib.auth.models import User
from django.db import models
from item.models import Item


class Conversation(models.Model):
    items = models.ForeignKey(
        Item, on_delete=models.CASCADE, related_name="conversations"
    )
    member = models.ManyToManyField(User, related_name="conversations")
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-modified_at",)


class ConversationMessage(models.Model):
    conversation = models.ForeignKey(
        Conversation, related_name="conversation", on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User, related_name="created_message", on_delete=models.CASCADE
    )
    content = models.TextField()


# Create your models here.
