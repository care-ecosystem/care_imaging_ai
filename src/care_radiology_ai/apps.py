from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

PLUGIN_NAME = "care_radiology_ai"


class CareRadiologyAiConfig(AppConfig):
    name = PLUGIN_NAME
    verbose_name = _("Care Radiology AI")

    def ready(self):
        import care_radiology_ai.signals  # noqa: F401
        import care_radiology_ai.tasks  # noqa: F401
