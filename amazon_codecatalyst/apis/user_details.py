from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_user_details_error import GetUserDetailsErrorBody, get_user_details_error_mapper
from ..models.get_user_details_response import GetUserDetailsResponse
from ..server.server import Server


class UserDetails:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserDetailsWithRawResponse(client, server, auth)

    def get_user_details(
        self,
        *,
        id_: str | None = None,
        user_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUserDetailsResponse:
        """Returns information about a user.

        Args:
            id_: The system-generated unique ID of the user.
            user_name: The name of the user as displayed in Amazon CodeCatalyst.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.get_user_details(id_=id_, user_name=user_name, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UserDetailsWithRawResponse:
        return self._with_raw_response


class AsyncUserDetails:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserDetailsWithRawResponse(client, server, auth)

    async def get_user_details(
        self,
        *,
        id_: str | None = None,
        user_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUserDetailsResponse:
        """Returns information about a user.

        Args:
            id_: The system-generated unique ID of the user.
            user_name: The name of the user as displayed in Amazon CodeCatalyst.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_user_details(
                id_=id_, user_name=user_name, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUserDetailsWithRawResponse:
        return self._with_raw_response


class UserDetailsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_user_details(
        self,
        *,
        id_: str | None = None,
        user_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUserDetailsResponse, GetUserDetailsErrorBody]:
        """Returns information about a user.

        Args:
            id_: The system-generated unique ID of the user.
            user_name: The name of the user as displayed in Amazon CodeCatalyst.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/userDetails"),
            query_params=[param[str | None]("id", id_), param[str | None]("userName", user_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUserDetailsResponse],
            error_mapper=get_user_details_error_mapper,
            request_options=request_options,
        )


class AsyncUserDetailsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_user_details(
        self,
        *,
        id_: str | None = None,
        user_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUserDetailsResponse, GetUserDetailsErrorBody]:
        """Returns information about a user.

        Args:
            id_: The system-generated unique ID of the user.
            user_name: The name of the user as displayed in Amazon CodeCatalyst.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/userDetails"),
            query_params=[param[str | None]("id", id_), param[str | None]("userName", user_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUserDetailsResponse],
            error_mapper=get_user_details_error_mapper,
            request_options=request_options,
        )
