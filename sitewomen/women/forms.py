from django import forms
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from string import ascii_letters, digits
from .models import Category, Husband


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


class AddPostForm(forms.Form):
    """
    To give any field a diff css class or add new styles we need to
    use attrs={'class': '<name_of_the_class>'} in widget attribute.
    """

    title = forms.CharField(
        max_length=255,
        min_length=5,
        label="Title",
        widget=forms.TextInput(attrs={"class": "form-input"}),
        error_messages={
            "min_length": "The title is too short!",
            "required": "The title is required!",
        },
        # validators=[CheckStringValidator()],
    )
    slug = forms.SlugField(
        max_length=255,
        label="URL",
        validators=[
            MinLengthValidator(5, message="Slug must be at least 5 symbols!"),
            MaxLengthValidator(100, message="Too many symbols. Max is 100."),
        ],
    )
    content = forms.CharField(
        widget=forms.Textarea(attrs={"cols": 50, "rows": 5}),
        required=False,
        label="Text",
    )
    is_published = forms.BooleanField(required=False, initial=True, label="Status")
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

    def clean_title(self):
        """Instead of using CheckStringValidator"""
        title = self.cleaned_data["title"]
        ALLOWED_CHARS = ascii_letters + digits + "- "
        message = "The title should only contain letters, numbers, hyphens, and spaces."

        if not (set(title) <= set(ALLOWED_CHARS)):
            raise ValidationError(message)
