from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .generator import ProjectConfig


@dataclass
class TemplateManifest:
    type: str
    label: str
    description: str


class TemplateProvider(ABC):
    @abstractmethod
    def manifest(self) -> TemplateManifest:
        ...

    @abstractmethod
    def extra_files(self, config: ProjectConfig) -> dict[str, str]:
        ...


class TemplateRegistry:
    _providers: dict[str, TemplateProvider] = {}

    @classmethod
    def register(cls, provider: TemplateProvider) -> None:
        m = provider.manifest()
        cls._providers[m.type] = provider

    @classmethod
    def get(cls, template_type: str) -> TemplateProvider | None:
        return cls._providers.get(template_type)

    @classmethod
    def all(cls) -> list[TemplateManifest]:
        return [p.manifest() for p in cls._providers.values()]
