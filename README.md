# Care Radiology AI

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](https://github.com/care-ecosystem/care_radiology_ai)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-4.2%2B-green.svg)](https://www.djangoproject.com/)
[![eGov Foundation](https://img.shields.io/badge/eGov-Foundation-orange.svg)](https://egov.org.in)

AI-assisted radiology plugin for [CARE](https://github.com/ohcnetwork/care), following the `EMRBaseViewSet` + `EMRResource` pattern. Companion to `care_radiology` (DICOM/PACS).

**Developed by**: [eGov Foundation](https://egov.org.in)

## Quick Links

- 📖 **CARE Platform**: [ohcnetwork/care](https://github.com/ohcnetwork/care)
- 🐛 **Report Issues**: [GitHub Issues](https://github.com/care-ecosystem/care_radiology_ai/issues)
- 🏢 **eGov Foundation**: [egov.org.in](https://egov.org.in)
- 📧 **Contact**: [pranav.rutagi@egovernments.org](mailto:pranav.rutagi@egovernments.org)

## Getting Started

### 1. Register with CARE
Copy `plug_config_example.py` snippet into `care/plug_config.py`.

### 2. Run migrations
```bash
python manage.py makemigrations care_radiology_ai  # once models exist
python manage.py migrate
```

## Architecture

| Layer | File |
|-------|------|
| Health check | `urls.py` (`/api/care_radiology_ai/health/`) |

No models, permissions or API resources yet.

## GitHub Actions

`trigger-care-build.yml` dispatches a build event to the CARE backend repo on every push to `main` or `develop`.
Set the `CARE_REPO_DISPATCH_TOKEN` secret in your repo settings.
