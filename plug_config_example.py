# Copy this snippet into care's plug_config.py to register the plugin.

from plugs.plug import Plug

care_radiology_ai_plugin = Plug(
    name="care_radiology_ai",
    package_name="/app/care_radiology_ai",  # local dev path; use git+https://<repo>.git in production
    version="",  # keep empty for local dev; "@main" for production
    configs={},
)

# In plug_config.py, add to plugs list:
# plugs = [
#     care_radiology_ai_plugin,
# ]
