from django import forms


class TaskForm(forms.Form):
    title = forms.CharField(
        max_length=100,
        required=True
    )

    description = forms.CharField(
        widget=forms.Textarea,
        required=True
    )

    def clean_title(self):
        title = self.cleaned_data['title']
        return title.strip()