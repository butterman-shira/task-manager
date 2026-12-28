import asyncio
from collections import Counter

from app.activity_log import ActivityLog
from app.decorators import measure_time
from app.repositories import report_repository


@measure_time
async def get_summary():
    by_status = await report_repository.count_by_status()
    return {
        "total_tasks": sum(by_status.values()),
        "open_tasks": by_status.get("open", 0),
        "by_status": by_status,
        "average_close_hours": await report_repository.average_close_hours(),
    }


def count_activity():
    log = ActivityLog("requests.log")
    users = Counter(entry["user"] for entry in log)
    failed = sum(1 for entry in log if int(entry["status"]) >= 400)
    return {
        "total_requests": len(log),
        "failed_requests": failed,
        "by_user": dict(users.most_common(5)),
    }


@measure_time
async def get_activity():
    return await asyncio.to_thread(count_activity)