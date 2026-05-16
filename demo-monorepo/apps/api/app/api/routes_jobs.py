from fastapi import APIRouter, Depends

from ..core.auth import CurrentUser, require_user
from ..services.jobs_service import JobsService

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("")
def list_jobs(
    q: str,
    user: CurrentUser = Depends(require_user),
    service: JobsService = Depends(JobsService),
) -> dict:
    jobs = service.search_jobs(query=q, user_id=user.user_id)
    return {"items": jobs, "count": len(jobs)}
