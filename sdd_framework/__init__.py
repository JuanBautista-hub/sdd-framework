__all__ = ["ProjectConfig", "generate_project", "build_zip_bytes"]

from .generator import ProjectConfig, build_zip_bytes, generate_project
from .registry import TemplateRegistry
from ._blank import BlankTemplate
from ._demo_login import DemoLoginTemplate
from ._demo_console import DemoConsoleTemplate
from ._demo_existing import DemoExistingTemplate
from ._demo_jira import DemoJiraTemplate

TemplateRegistry.register(BlankTemplate())
TemplateRegistry.register(DemoLoginTemplate())
TemplateRegistry.register(DemoConsoleTemplate())
TemplateRegistry.register(DemoExistingTemplate())
TemplateRegistry.register(DemoJiraTemplate())
