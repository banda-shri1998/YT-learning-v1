import re
from django.shortcuts import get_object_or_404, redirect, render
from item.models import Item
from django.contrib.auth.decorators import login_required
from .models import Conversation
from .forms import ConversationMessageForm


@login_required
def new_conversation(req, item_pk):
    item = get_object_or_404(Item, pk=item_pk)

    if item.created_by == req.user:
        return redirect("dashboard:index")

    conversations = Conversation.objects.filter(items=item).filter(
        member__in=[req.user.id]
    )

    if conversations:
        # pass  # redirect to conversation
        return redirect('conversation:detail', pk=conversations.first().id) # type: ignore
    if req.method == "POST":
        form = ConversationMessageForm(req.POST)

        if form.is_valid():
            conversation = Conversation.objects.create(items=item)
            conversation.member.add(req.user)
            conversation.member.add(item.created_by)
            conversation.save()

            conversation_msg = form.save(commit=False)
            conversation_msg.conversation = conversation
            conversation_msg.created_by = req.user
            conversation_msg.save()

            return redirect("item:detail", pk=item_pk)
    else:
        form = ConversationMessageForm()

    return render(req, "conversation/new.html", {"form": form})


@login_required
def inbox(req):
    conversations = Conversation.objects.filter(member__in=[req.user.id])
    return render(req, "conversation/inbox.html", {"conversation": conversations})


@login_required
def detail(req, pk):
    conversation = Conversation.objects.filter(member__in=[req.user.id]).get(pk=pk)

    if req.method == "POST":
        form = ConversationMessageForm(req.POST)

        if form.is_valid():
            conversation_msg = form.save(commit=False)
            conversation_msg.conversation = conversation
            conversation_msg.created_by = req.user
            conversation_msg.save()

            conversation.save()
            return redirect("conversation:detail", pk=pk)
    else:
        form = ConversationMessageForm()

    return render(
        req, "conversation/detail.html", {"conversation": conversation, "form": form}
    )


# Create your views here.
