from django import forms

from Mform.models import *

class TopicModelForm(forms.ModelForm):
    class Meta():# it will provide the data which required by the outer class to create the model form.
        model=Topic
        fields='__all__'
        
class WebpageModelForm(forms.ModelForm):
    class Meta():
        model=Webpage
        fields='__all__'# give all the field present in the model
        
class AccessRecordModelForm(forms.ModelForm):
    class Meta():
        model=AccessRecord
        fields='__all__'