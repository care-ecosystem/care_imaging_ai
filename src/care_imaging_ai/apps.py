from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

PLUGIN_NAME = "care_imaging_ai"


class CareImagingAiConfig(AppConfig):
    name = PLUGIN_NAME
    verbose_name = _("Care Imaging AI")

    def ready(self):
        import care_imaging_ai.signals  # noqa: F401
        import care_imaging_ai.tasks  # noqa: F401
