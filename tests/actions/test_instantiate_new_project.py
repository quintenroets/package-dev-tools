import cli
import pytest
from superpathlib import Path

from package_dev_tools.actions.instantiate_new_project import ProjectInstantiator
from package_dev_tools.utils import paths


@pytest.mark.usefixtures("repository_path")
def test_instantiate_new_project() -> None:
    project_name = "package-dev-tools"
    ProjectInstantiator(project_name=project_name).run()
    assert project_name in Path("pyproject.toml").text
    assert "=" not in paths.readme.text


@pytest.mark.usefixtures("repository_path")
def test_second_application_no_changes() -> None:
    project_name = "package-dev-tools"
    ProjectInstantiator(project_name=project_name).run()
    ProjectInstantiator(project_name=project_name, commit=False).run()
    changes = cli.capture_output("git status --porcelain")
    assert not changes
