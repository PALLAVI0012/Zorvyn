from fastapi import HTTPException, Header

def get_current_role(x_role: str = Header(None, alias="X-Role")) -> str:
    if x_role is None:
        return "viewer"
    if x_role not in ["viewer", "analyst", "admin"]:
        raise HTTPException(status_code=400, detail="Invalid role")
    return x_role