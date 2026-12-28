from fastapi import HTTPException, Request


def require_role(*roles):
    def check(request: Request):
        if request.state.user["role"] not in roles:
            raise HTTPException(status_code=403, detail="אין לך הרשאה לפעולה הזו")
        return request.state.user

    return check