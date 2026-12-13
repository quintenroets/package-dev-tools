from dataclasses import dataclass, field

from superpathlib import Path

from package_dev_tools.utils import paths


@dataclass
class ReadmeCleaner:
    """
    Remove documentation that is irrelevant for derived projects.
    """

    path: Path = field(default_factory=Path.cwd)
    delimiter: str = "#" * 6 + " " + "=" * 60
    keyword: str = "## Usage\n"

    def run(self) -> None:
        path = self.path / paths.readme
        if self.delimiter in path.text:
            text_parts = path.text.split(self.delimiter)
            text_parts[0] = text_parts[0].split(self.keyword)[0]
            path.text = self.keyword.join(text_parts)
