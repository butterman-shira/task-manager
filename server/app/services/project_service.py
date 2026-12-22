from app.repositories import project_repository
from app.schemas.project import ProjectCreate


def get_projects():
    return project_repository.get_all()


def create_project(project: ProjectCreate):
    if project_repository.get_by_name(project.name):
        raise ValueError("כבר קיים פרויקט בשם הזה")
    return project_repository.add(project.name, project.description)