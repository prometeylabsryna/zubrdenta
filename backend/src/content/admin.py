from django.contrib import admin
from django.db.models import Case, IntegerField, When
from django.utils.html import format_html
from tinymce.widgets import TinyMCE
from unfold.admin import ModelAdmin, TabularInline

from src.core.admin_utils import SingletonModelAdmin

from .admin_utils import admin_image_preview, admin_site_image_preview
from .forms import ContactsSectionAdminForm
from .models import (
    AboutPillar,
    AboutSection,
    BracesTeaser,
    BracketGroup,
    BracketType,
    BreketiPage,
    ContactsSection,
    HeroSection,
    Service,
    ServicesSection,
)
from .models_media import MASCOT_ADMIN_ORDER, MASCOT_KEYS, MASCOT_PLACEMENT, MascotImage, SiteImage


class RichTextAdmin(SingletonModelAdmin):
    rich_text_fields: tuple[str, ...] = ()

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name in self.rich_text_fields:
            kwargs['widget'] = TinyMCE()
        return super().formfield_for_dbfield(db_field, request, **kwargs)


@admin.register(HeroSection)
class HeroSectionAdmin(SingletonModelAdmin):
    fieldsets = (
        (
            'Тексти банера',
            {
                'fields': (
                    'badge',
                    'title_prefix',
                    'title_highlight',
                    'title_suffix',
                    'text',
                    'cta_primary',
                    'cta_secondary',
                ),
            },
        ),
    )


@admin.register(AboutSection)
class AboutSectionAdmin(SingletonModelAdmin):
    readonly_fields = ('image_preview',)
    fieldsets = (
        (
            'Тексти',
            {
                'fields': (
                    'label',
                    'title',
                    'paragraph_1',
                    'paragraph_2',
                    'cta_text',
                ),
            },
        ),
        (
            'Фото',
            {
                'fields': (
                    'image_preview',
                    'image',
                    'image_static',
                ),
                'description': 'Завантажте нове фото або залиште поле порожнім — використається статичний файл.',
            },
        ),
    )

    @admin.display(description='Поточне фото')
    def image_preview(self, obj):
        if obj.image:
            return admin_image_preview(obj.image, max_height=160)
        return format_html(
            '<p style="margin:0 0 8px;color:#64748b;">Статичне фото: <code>{}</code></p>'
            '<p style="margin:0;color:#64748b;">Завантажте фото вище або змініть статичний шлях.</p>',
            obj.image_static,
        )


@admin.register(AboutPillar)
class AboutPillarAdmin(ModelAdmin):
    list_display = ('title', 'icon', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'text')


@admin.register(ServicesSection)
class ServicesSectionAdmin(SingletonModelAdmin):
    pass


@admin.register(Service)
class ServiceAdmin(ModelAdmin):
    list_display = ('title', 'icon', 'order', 'is_active', 'is_kids')
    list_editable = ('order', 'is_active', 'is_kids')
    list_filter = ('is_active', 'is_kids')
    search_fields = ('title',)


@admin.register(BracesTeaser)
class BracesTeaserAdmin(RichTextAdmin):
    rich_text_fields = ('text',)


@admin.register(ContactsSection)
class ContactsSectionAdmin(SingletonModelAdmin):
    form = ContactsSectionAdminForm
    fieldsets = (
        (
            'Контактні дані',
            {
                'fields': (
                    'site_phone',
                    'site_phone_raw',
                    'site_email',
                    'site_address',
                    'site_schedule',
                    'site_zubroom_url',
                    'site_zubroom_link_text',
                    'site_instagram_url',
                    'site_telegram_url',
                    'site_maps_url',
                    'site_maps_embed_url',
                ),
            },
        ),
        (
            'Заголовки секції',
            {
                'fields': (
                    'label',
                    'title',
                ),
            },
        ),
        (
            'Підписи блоків',
            {
                'fields': (
                    'phone_label',
                    'email_label',
                    'website_label',
                    'address_label',
                    'schedule_label',
                ),
            },
        ),
        (
            'Кнопки',
            {
                'fields': (
                    'call_button',
                    'maps_button',
                ),
            },
        ),
        (
            'Футер',
            {
                'fields': (
                    'footer_contacts_label',
                    'footer_nav_label',
                ),
            },
        ),
    )

    def get_form(self, request, obj=None, **kwargs):
        # Поля site_* є лише на формі (дані з SiteSettings), не на моделі ContactsSection.
        return ContactsSectionAdminForm


@admin.register(BreketiPage)
class BreketiPageAdmin(RichTextAdmin):
    rich_text_fields = ('hero_text', 'intro_text', 'cta_text', 'meta_description')
    fieldsets = (
        (
            'Hero',
            {
                'fields': (
                    'hero_label',
                    'hero_title',
                    'hero_text',
                ),
            },
        ),
        (
            'Контент',
            {
                'fields': ('intro_text',),
            },
        ),
        (
            'CTA внизу сторінки',
            {
                'fields': (
                    'cta_label',
                    'cta_title',
                    'cta_text',
                    'cta_call_button',
                    'cta_contacts_button',
                ),
            },
        ),
        (
            'SEO',
            {
                'fields': ('meta_description',),
            },
        ),
    )


class BracketTypeInline(TabularInline):
    model = BracketType
    extra = 0
    fields = ('title', 'slug', 'order', 'is_active')


@admin.register(BracketGroup)
class BracketGroupAdmin(ModelAdmin):
    list_display = ('title', 'group_type', 'order')
    inlines = [BracketTypeInline]


@admin.register(BracketType)
class BracketTypeAdmin(RichTextAdmin):
    rich_text_fields = ('description',)
    list_display = ('title', 'group', 'order', 'is_active')
    list_filter = ('group', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')


class BaseSiteImageAdmin(ModelAdmin):
    list_display = ('label_display', 'preview_thumb', 'source_display', 'updated_at')
    list_display_links = ('label_display',)
    readonly_fields = ('key', 'label_display', 'preview_large', 'updated_at')
    fields = ('key', 'label_display', 'preview_large', 'image', 'static_path', 'alt_text', 'updated_at')

    def has_add_permission(self, request) -> bool:
        return False

    def has_delete_permission(self, request, obj=None) -> bool:
        return False

    @admin.display(description='Зображення')
    def label_display(self, obj):
        return obj.get_key_display()

    @admin.display(description='Превʼю')
    def preview_thumb(self, obj):
        return admin_site_image_preview(obj, max_height=48)

    @admin.display(description='Джерело')
    def source_display(self, obj):
        if obj.has_upload:
            return format_html('<span style="color:#16a34a;">завантажене</span>')
        return format_html('<span style="color:#64748b;">статичне</span>')

    @admin.display(description='Попередній перегляд')
    def preview_large(self, obj):
        preview = admin_site_image_preview(obj, max_height=200)
        if obj.has_upload:
            caption = format_html(
                '<p style="margin:8px 0 0;color:#64748b;">На сайті показується завантажене фото.</p>'
            )
        else:
            caption = format_html(
                '<p style="margin:8px 0 0;color:#64748b;">На сайті показується статичний файл: <code>{}</code></p>',
                obj.static_path,
            )
        return format_html('{}{}', preview, caption)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        if obj and 'image' in form.base_fields:
            form.base_fields['image'].help_text = (
                'Завантажте JPG або PNG. Якщо поле порожнє — на сайті лишиться статичний файл.'
            )
        return form


@admin.register(SiteImage)
class SiteImageAdmin(BaseSiteImageAdmin):
    def get_queryset(self, request):
        return super().get_queryset(request).exclude(key__in=MASCOT_KEYS)


@admin.register(MascotImage)
class MascotImageAdmin(BaseSiteImageAdmin):
    list_display = ('label_display', 'placement_display', 'preview_thumb', 'source_display', 'updated_at')
    list_display_links = ('label_display',)
    list_before_template = 'admin/mascot_changelist_hint.html'
    readonly_fields = BaseSiteImageAdmin.readonly_fields + ('placement_detail', 'static_path')
    fields = ('key', 'label_display', 'placement_detail', 'preview_large', 'image', 'static_path', 'updated_at')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        order_cases = [
            When(key=key, then=index)
            for index, key in enumerate(MASCOT_ADMIN_ORDER)
        ]
        return qs.annotate(
            _mascot_order=Case(
                *order_cases,
                default=len(MASCOT_ADMIN_ORDER),
                output_field=IntegerField(),
            )
        ).order_by('_mascot_order')

    @admin.display(description='Де на сайті')
    def placement_display(self, obj):
        placement = MASCOT_PLACEMENT.get(obj.key, {})
        return placement.get('short', '—')

    @admin.display(description='Розміщення на сайті')
    def placement_detail(self, obj):
        placement = MASCOT_PLACEMENT.get(obj.key, {})
        detail = placement.get('detail')
        if not detail:
            return '—'
        return format_html(
            '<p style="margin:0;color:#334155;line-height:1.6;">{}</p>',
            detail,
        )

    @admin.display(description='Попередній перегляд')
    def preview_large(self, obj):
        preview = admin_site_image_preview(obj, max_height=200)
        placement = MASCOT_PLACEMENT.get(obj.key, {})
        detail = placement.get('detail', '')
        if obj.has_upload:
            caption = format_html(
                '<p style="margin:8px 0 0;color:#64748b;line-height:1.6;">'
                'На сайті показується завантажене фото.<br>{}'
                '</p>',
                detail,
            )
        else:
            caption = format_html(
                '<p style="margin:8px 0 0;color:#64748b;line-height:1.6;">'
                'На сайті показується статичний файл: <code>{}</code><br>{}'
                '</p>',
                obj.static_path,
                detail,
            )
        return format_html('{}{}', preview, caption)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        if obj and 'image' in form.base_fields:
            placement = MASCOT_PLACEMENT.get(obj.key, {})
            detail = placement.get('detail', '')
            form.base_fields['image'].help_text = (
                f'{detail} '
                'Завантажте JPG або PNG — після збереження зображення одразу зʼявиться на сайті.'
            )
        if obj and 'static_path' in form.base_fields:
            form.base_fields['static_path'].help_text = (
                'Резервний файл, якщо завантаження не додано. Змінювати не потрібно.'
            )
        return form
