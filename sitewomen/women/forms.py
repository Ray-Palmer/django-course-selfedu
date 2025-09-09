from django import forms
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from string import ascii_letters, digits
from .models import Category, Husband, Women


@deconstructible
class CheckStringValidator:
    ALLOWED_CHARS = ascii_letters + digits + "- "
    code = "check_string"

    def __init__(self, message=None):
        self.message = (
            message
            if message
            else "The title should only contain letters, numbers, hyphens, and spaces."
        )

    def __call__(self, value, *args, **kwargs):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message, code=self.code)


class AddPostForm(forms.ModelForm):
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="No category selected",
        label="Category",
    )
    husband = forms.ModelChoiceField(
        queryset=Husband.objects.all(),
        empty_label="Not married",
        required=False,
        label="Husband",
    )

    class Meta:
        model = Women
        # fields = "__all__"  # all fields
        fields = ["title", "slug", "content", "is_published", "cat", "husband", "tags"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-input"}),
            "content": forms.Textarea(attrs={"cols": 50, "rows": 5}),
        }
        labels = {"slug": "URL"}

    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) > 50:
            raise ValidationError("The title is too long. Max length is 50 sybmols.")
        return title


class UploadFileForm(forms.Form):
    # file = forms.FileField(label="File")
    # To use ImageField we need to install Pillow module, that will be used automatically by Django
    # This field is used for images specifically
    file = forms.ImageField(label="File")
