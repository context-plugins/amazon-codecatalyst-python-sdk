from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PersistentStorageConfiguration(SdkBaseModel):
    size_in_gi_b: int = Field(alias="sizeInGiB")
    """The size of the persistent storage in gigabytes (specifically GiB). Valid values for storage are based on memory
    sizes in 16GB increments. Valid values are 16, 32, and 64."""


class PersistentStorageConfigurationDict(TypedDict):
    size_in_gi_b: int
