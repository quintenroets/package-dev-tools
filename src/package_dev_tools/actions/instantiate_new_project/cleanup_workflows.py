from dataclasses import dataclass, field

from superpathlib import Path

from package_dev_tools.utils import paths


@dataclass
class WorkflowsCleaner:
    path: Path = field(default_factory=Path.cwd)
    template_only_workflows: tuple[str, ...] = (
        "instantiate-new-project.yml",
        "trigger-template-sync.yml",
    )

    def run(self) -> None:
        """
        Some workflows in the template repository do not need to run in derived
        repositories.
        This action removes them from newly instantiated projects
        derived from the template repository.
        """
        for name in self.template_only_workflows:
            (self.path / paths.workflows / name).unlink(missing_ok=True)
