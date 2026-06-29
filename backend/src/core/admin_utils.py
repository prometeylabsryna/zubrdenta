from django.http import HttpResponseRedirect
from django.urls import reverse
from unfold.admin import ModelAdmin


class SingletonModelAdmin(ModelAdmin):
    """Редірект з changelist одразу на форму редагування єдиного запису."""

    def has_add_permission(self, request) -> bool:
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None) -> bool:
        return False

    def changelist_view(self, request, extra_context=None):
        obj, _ = self.model.objects.get_or_create(pk=1)
        app_label = self.model._meta.app_label
        model_name = self.model._meta.model_name
        return HttpResponseRedirect(
            reverse(f'admin:{app_label}_{model_name}_change', args=[obj.pk])
        )
