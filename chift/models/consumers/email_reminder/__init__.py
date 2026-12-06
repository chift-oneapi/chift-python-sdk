from typing import ClassVar

from chift.api.mixins import CreateMixin


class EmailReminder(CreateMixin[bool]):
    """Sends the consumer the reminder email of your account.

    With a `syncid` the email asks to complete that sync, without it to activate the
    connection. The API answers 422 when the consumer has nothing left to complete.
    """

    chift_vertical: ClassVar = "reminders"
    chift_model: ClassVar = ""

    def create(self, data=None, client=None, params=None) -> bool:
        return super().create(data or {}, map_model=False, client=client, params=params)
