from django import template
from django.contrib.auth import get_user_model

register = template.Library()

@register.filter
def get_item(dictionary, key):
    if dictionary is None:
        return None
    return dictionary.get(key)


@register.filter
def get_other_user(room, user):
    return room.get_other_user(user)