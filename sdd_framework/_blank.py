from __future__ import annotations

from .generator import ProjectConfig, _user_management_vision_text, _user_management_business_rules_text, _user_management_user_flows_text, _normalize_template_type
from .registry import TemplateManifest, TemplateProvider


class BlankTemplate(TemplateProvider):
    def manifest(self) -> TemplateManifest:
        return TemplateManifest(
            type="blank",
            label="Blank",
            description="Start from the canonical SDD scaffold",
        )

    def extra_files(self, config: ProjectConfig) -> dict[str, str]:
        tt = _normalize_template_type(config.template_type)
        return {
            ".spec-hub/product/modules/01_user_management/product-vision.md": _user_management_vision_text(tt),
            ".spec-hub/product/modules/01_user_management/business-rules.md": _user_management_business_rules_text(tt),
            ".spec-hub/product/modules/01_user_management/user-flows.md": _user_management_user_flows_text(tt),
        }
