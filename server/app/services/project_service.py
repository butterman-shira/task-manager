from app.schemas.project import ProjectCreate

projects = []


def get_projects():
    return projects


def create_project(project: ProjectCreate):
    for existing in projects:
        if existing["name"] == project.name:
            raise ValueError("כבר קיים פרויקט בשם הזה")

    new_project = {"id": len(projects) + 1, **project.model_dump()}
    projects.append(new_project)
    return new_project