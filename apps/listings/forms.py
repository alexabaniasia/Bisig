from django import forms
from django.core.files.uploadedfile import UploadedFile

from .models import Listing

MAX_IMAGE_MB = 5


class ListingForm(forms.ModelForm):
    LISTING_TYPE_CHOICES = [
        ("offer", "I'm offering this skill"),
        ("request", "I need help with this"),
    ]

    listing_type = forms.ChoiceField(choices=LISTING_TYPE_CHOICES)

    class Meta:
        model = Listing
        fields = ["category", "title", "description", "listing_type", "image"]

    def clean_image(self):
        image = self.cleaned_data.get("image")
        # Only check new uploads (image is False when "remove" is ticked)
        if isinstance(image, UploadedFile) and image.size > MAX_IMAGE_MB * 1024 * 1024:
            raise forms.ValidationError(f"Please choose a photo smaller than {MAX_IMAGE_MB} MB.")
        return image
