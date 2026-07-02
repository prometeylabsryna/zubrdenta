from django import forms
from django.core.exceptions import ValidationError
from unfold.overrides import FORMFIELD_OVERRIDES

from src.core.models import SiteSettings

from .models import AboutSection
from .models_ui import ContactsSection

SITE_CONTACT_FIELDS = (
    'phone',
    'phone_raw',
    'email',
    'address',
    'schedule',
    'zubroom_url',
    'zubroom_link_text',
    'instagram_url',
    'telegram_url',
    'maps_url',
    'maps_embed_url',
)


def _site_settings_formfield(model_field):
    for klass in type(model_field).mro():
        if klass in FORMFIELD_OVERRIDES:
            return model_field.formfield(**FORMFIELD_OVERRIDES[klass])
    return model_field.formfield()


class AboutSectionAdminForm(forms.ModelForm):
    class Meta:
        model = AboutSection
        fields = '__all__'

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if not image:
            return image

        width = getattr(image, 'width', None)
        height = getattr(image, 'height', None)
        if not width or not height:
            return image

        if width < AboutSection.ABOUT_IMAGE_MIN_WIDTH or height < AboutSection.ABOUT_IMAGE_MIN_HEIGHT:
            raise ValidationError(
                f'Занадто маленьке фото ({width} × {height} px). '
                f'Мінімум — {AboutSection.ABOUT_IMAGE_MIN_WIDTH} × {AboutSection.ABOUT_IMAGE_MIN_HEIGHT} px.'
            )

        aspect = width / height
        target = AboutSection.ABOUT_IMAGE_ASPECT
        tolerance = AboutSection.ABOUT_IMAGE_ASPECT_TOLERANCE
        if abs(aspect - target) > tolerance:
            raise ValidationError(
                f'Співвідношення сторін {width} × {height} px не підходить для блоку. '
                f'Завантажте фото у пропорції 3∶4, наприклад '
                f'{AboutSection.ABOUT_IMAGE_WIDTH} × {AboutSection.ABOUT_IMAGE_HEIGHT} px.'
            )

        return image


class ContactsSectionAdminForm(forms.ModelForm):
    class Meta:
        model = ContactsSection
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        site = SiteSettings.load()
        for field_name in SITE_CONTACT_FIELDS:
            model_field = SiteSettings._meta.get_field(field_name)
            form_field = _site_settings_formfield(model_field)
            form_field.initial = getattr(site, field_name)
            self.fields[f'site_{field_name}'] = form_field

    def save(self, commit=True):
        instance = super().save(commit=commit)
        site = SiteSettings.load()
        for field_name in SITE_CONTACT_FIELDS:
            setattr(site, field_name, self.cleaned_data[f'site_{field_name}'])
        if commit:
            site.save()
        return instance
