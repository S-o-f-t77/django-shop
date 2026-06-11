from django import forms

from contacts.models import ContactModel


class ContactModelForm(forms.Form):
    class Meta:
        model = ContactModel
        fields = '__all__'