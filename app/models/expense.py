from datetime import datetime
from typing import Optional


class Expense:
    """In-memory expense model (replace with database model in production)"""

    def __init__(
        self,
        id: int,
        title: str,
        amount: float,
        category: str,
        description: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id
        self.title = title
        self.amount = amount
        self.category = category
        self.description = description
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
        self.updated_at = datetime.now()
