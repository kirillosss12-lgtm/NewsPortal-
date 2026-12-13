from django import template

register = template.Library()

BAD_WORDS = ['редиска', 'дурак', 'плохой']


@register.filter()
def censor(value):
    if not isinstance(value, str):
        raise TypeError('Фильтр censor применяется только к строкам.')

    words = value.split()
    result = []
    for word in words:
        clean_word = word.strip('.,!?;:"\'()').lower()
        if clean_word in BAD_WORDS:
            censored = word[0] + '*' * (len(word) - 1)
            result.append(censored)
        else:
            result.append(word)
    return ' '.join(result)
