from django import forms
from django.forms import ModelForm
from tweetapp.models import Tweet

class AddTweetForm(ModelForm):
    class Meta:
        model = Tweet
        fields = ['message']
        widgets = {
            'message': forms.Textarea()
        }

class AddTweetModelForm(ModelForm):
    class Meta:
        model = Tweet
        fields = ['message']
        widgets = {
            'message': forms.Textarea()
        }