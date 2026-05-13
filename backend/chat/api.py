from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Conversation
from useraccount.models import User
from .serializers import ConversationListSerializer, ConversationDetailSerializer, ConversationMessageSerializer


@api_view(['GET'])
def conversation_list(request):
  user = request.user
  conversations = Conversation.objects.filter(users=user).distinct()
  serializer = ConversationListSerializer(conversations, many=True)

  return Response(serializer.data)


@api_view(["GET"])
def conversation_detail(request, pk):
  conversation = request.user.conversations.get(pk=pk)

  conversation_serializer = ConversationDetailSerializer(conversation,
                                                         many=False)
  messages_serializer = ConversationMessageSerializer(
      conversation.messages.all(), many=True)

  return Response({
      'conversation': conversation_serializer.data,
      'messages': messages_serializer.data
  })


@api_view(['GET'])
def conversations_start(request, user_id):
  conversations = Conversation.objects.filter(users__in=[user_id]).filter(
      users__in=[request.user.id])
  if conversations.count() > 0:
    conversation = conversations.first()
    return JsonResponse({'success': True, 'conversation_id': conversation.id})

  else:
    user = User.objects.get(pk=user_id)
    conversation = Conversation.objects.create()
    conversation.users.add(request.user)
    conversation.users.add(user)
    return JsonResponse({'success': True, 'conversation_id': conversation.id})
