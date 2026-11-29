from django import forms
from .models import UserSettings

class UserSettingsForm(forms.ModelForm):
    class Meta:
        model = UserSettings
        fields = ['dark_mode', 'show_contact_number']
        widgets = {
            'dark_mode': forms.CheckboxInput(attrs={
                'class': 'toggle-checkbox',
                'onchange': 'this.form.submit()',
            }),
            'show_contact_number': forms.CheckboxInput(attrs={
                'class': 'toggle-checkbox',
                'onchange': 'this.form.submit()',
            }),
        }