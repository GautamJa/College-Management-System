from django import template

register = template.Library()

@register.filter
def pluck(list_of_dicts, key):
    """Extract a list of values from a list of dictionaries."""
    return [d.get(key) for d in list_of_dicts]
