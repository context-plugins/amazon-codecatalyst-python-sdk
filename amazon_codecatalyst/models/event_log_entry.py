from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .event_payload import EventPayload, EventPayloadDict
from .project_information import ProjectInformation, ProjectInformationDict
from .user_identity import UserIdentity, UserIdentityDict


class EventLogEntry(SdkBaseModel):
    id: str
    """The system-generated unique ID of the event."""

    event_name: str = Field(alias="eventName")
    """The name of the event."""

    event_type: str = Field(alias="eventType")
    """The type of the event."""

    event_category: str = Field(alias="eventCategory")
    """The category for the event."""

    event_source: str = Field(alias="eventSource")
    """The source of the event."""

    event_time: RFC3339DateTime = Field(alias="eventTime")
    """The time the event took place, in coordinated universal time (UTC) timestamp format as specified in RFC 3339."""

    operation_type: str = Field(alias="operationType")
    """The type of the event."""

    user_identity: UserIdentity = Field(alias="userIdentity")
    project_information: Optional[ProjectInformation] = Field(default=UNSET, alias="projectInformation")
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The system-generated unique ID of the request."""

    request_payload: Optional[EventPayload] = Field(default=UNSET, alias="requestPayload")
    response_payload: Optional[EventPayload] = Field(default=UNSET, alias="responsePayload")
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The code of the error, if any."""

    source_ip_address: Optional[str] = Field(default=UNSET, alias="sourceIpAddress")
    """The IP address of the user whose actions are recorded in the event."""

    user_agent: Optional[str] = Field(default=UNSET, alias="userAgent")
    """The user agent whose actions are recorded in the event."""


class EventLogEntryDict(TypedDict):
    id: str
    event_name: str
    event_type: str
    event_category: str
    event_source: str
    event_time: RFC3339DateTime
    operation_type: str
    user_identity: UserIdentityDict
    project_information: NotRequired[ProjectInformationDict]
    request_id: NotRequired[str]
    request_payload: NotRequired[EventPayloadDict]
    response_payload: NotRequired[EventPayloadDict]
    error_code: NotRequired[str]
    source_ip_address: NotRequired[str]
    user_agent: NotRequired[str]
