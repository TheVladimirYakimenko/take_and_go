from django import forms
from .models import Tag, Category


class SearchBarForm(forms.Form):
    sort_field = [
        ('-name', 'Популярное: по убыванию'),
        ('name', 'Популярное: по возрастанию'),
        ('-rating', 'Рейтинг: по убыванию'),
        ('rating', 'Рейтинг: по возрастанию'),
        ('-price', 'Цена: по убыванию'),
        ('price', 'Цена: по возрастанию')
        ]
    

    search = forms.CharField(label='Поиск', max_length=255, required=False,
                             widget=forms.TextInput(attrs={'placeholder': 'Поиск...',
                                                           'class': 'search'}))
    price_min = forms.DecimalField(label='Минимальная цена', required=False,
                                   widget=forms.NumberInput(attrs={'placeholder': 'от ...',
                                                                   'class': 'price_min'}))
    price_max = forms.DecimalField(label='Максимальная цена', required=False,
                                   widget=forms.NumberInput(attrs={'placeholder': 'до ...',
                                                                   'class': 'price_max'}))
    category = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label='Все категории', required=False)
    filters = forms.ModelChoiceField(queryset=Tag.objects.all(), empty_label='Все фильтры', required=False)
    sorting = forms.ChoiceField(choices=sort_field, required=True)