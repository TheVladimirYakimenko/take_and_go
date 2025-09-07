from django import template
from datetime import date

register = template.Library()

@register.simple_tag()
def get_default_avatar(user):

    gender = getattr(user, 'gender', None)
    birth_date = getattr(user, 'date_birth', None)
    age = 0

    if birth_date:
        today = date.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))


    is_adult = age >= 18

    if gender == 'M':
        if is_adult:
            result = '/media/avatars/default/male_adult.png'
        else:
            result = '/media/avatars/default/male_young.png'
    elif gender == 'F':
        if is_adult:
            result = '/media/avatars/default/female_adult.png'
        else:
            result = '/media/avatars/default/female_young.png'
    else:
        result = '/media/avatars/default/avatar.png'
    
    return result