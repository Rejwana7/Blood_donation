from django import template

register = template.Library()

@register.filter(name='get_item')
def get_item(dictionary, key):
    """Filter to retrieve dictionary values by key."""
    return dictionary.get(key)


@register.filter
def dictkey(value, key):
    """Retrieve a value from a dictionary by its key."""
    return value.get(key)