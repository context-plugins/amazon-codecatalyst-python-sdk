from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class V1SpacesEventLogsRequest(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    """The date and time when you want to start retrieving events, in coordinated universal time (UTC) timestamp format
    as specified in RFC 3339."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The time after which you do not want any events retrieved, in coordinated universal time (UTC) timestamp format
    as specified in RFC 3339."""

    event_name: Optional[str] = Field(default=UNSET, alias="eventName")
    """The name of the event."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to show in a single call to this API. If the number of results is larger than the
    number you specified, the response will include a NextToken element, which you can use to obtain additional
    results."""


class V1SpacesEventLogsRequestDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    event_name: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
