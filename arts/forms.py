from django import forms
from arts.models import Category, Materials, Tags

class CreateForm(forms.Form):
    title = forms.CharField()
    image = forms.ImageField(required=False)

    author = forms.CharField()
    description = forms.CharField(required=False)
    year_of_creation = forms.CharField(required=False)

    category = forms.ModelChoiceField(
        queryset=Category.objects.all(), 
        required=False)
    
    materials = forms.ModelMultipleChoiceField(
        queryset=Materials.objects.all(),
        required=False
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tags.objects.all(),
        required=False
    )    
    def clean(self):
        data = self.cleaned_data 
        if data.get("title") == data.get("author"):
            raise forms.ValidationError("Title and author must be different")
        return data 

    def clean_title(self):
        data = self.cleaned_data.get("title")
        if data == "title":
            raise forms.ValidationError("Title must be different")
        return data
    
    def clean_author(self):
        data = self.cleaned_data.get("author")
        if data == "author":
            raise forms.ValidationError("Author must be different")
        return data
    

class SearchForm(forms.Form):

    search = forms.CharField(required=False)
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False) 

    materials = forms.ModelMultipleChoiceField(queryset=Materials.objects.all(), required=False) 
    tags = forms.ModelMultipleChoiceField(queryset=Tags.objects.all(), required=False)