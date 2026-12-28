from app.repositories import report_repository


async def get_summary():
    by_status = await report_repository.count_by_status()
    return {
        "total_tasks": sum(by_status.values()),
        "open_tasks": by_status.get("open", 0),
        "by_status": by_status,
        "average_close_hours": await report_repository.average_close_hours(),
    }