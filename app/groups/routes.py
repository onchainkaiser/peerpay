from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db import models
from app.db.database import get_db
from app.groups import schemas
from app.auth.routes import get_current_user

router = APIRouter(prefix="/groups", tags=["Groups"])

@router.post("/")
async def create_group(group: schemas.GroupCreate, current_user: models.User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    new_group = models.Group(name=group.name, owner_id=current_user.id)
    db.add(new_group)
    await db.commit()
    await db.refresh(new_group)
    return {"message": "Group created", "group": {"id": new_group.id, "name": new_group.name}}

@router.get("/")
async def list_my_groups(current_user: models.User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Group).where(models.Group.owner_id == current_user.id)
    )
    groups = result.scalars().all()
    return groups

@router.post("/{group_id}/add-member/{user_id}")
async def add_member(group_id: int, user_id: int, current_user: models.User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Group).where(models.Group.id == group_id))
    group = result.scalar_one_or_none()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    if group.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not the group owner")

    result = await db.execute(select(models.User).where(models.User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    exists = await db.execute(
        select(models.GroupMember).where(
            models.GroupMember.group_id == group_id,
            models.GroupMember.user_id == user_id
        )
    )
    if exists.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="User already in group")

    new_member = models.GroupMember(group_id=group_id, user_id=user_id)
    db.add(new_member)
    await db.commit()
    return {"message": f"User {user.username} added to group {group.name}"}
