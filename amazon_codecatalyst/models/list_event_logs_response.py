from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_log_entry import EventLogEntry, EventLogEntryDict


class ListEventLogsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    items: list[EventLogEntry]
    """Information about each event retrieved in the list."""


class ListEventLogsResponseDict(TypedDict):
    next_token: NotRequired[str]
    items: list[EventLogEntryDict]
