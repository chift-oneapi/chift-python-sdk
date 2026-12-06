from typing import ClassVar

from chift.api.mixins import CreateMixin, DeleteMixin
from chift.openapi.models import AccessLink as AccessLinkModel


class AccessLink(CreateMixin[AccessLinkModel], DeleteMixin[AccessLinkModel]):
    """Stable links to the consumer's page, valid until they expire (7 days at most).

    Pass a `syncid` to open a sync of the consumer, or an `integrationid` to open the
    connection page of one integration.
    """

    chift_vertical: ClassVar = "access-links"
    chift_model: ClassVar = ""
    model = AccessLinkModel

    def create(self, data=None, client=None, params=None) -> AccessLinkModel:
        return super().create(data or {}, client=client, params=params)

    def delete(self, chift_id, client=None, params=None) -> bool:
        return super().delete(chift_id, client=client, params=params)
