from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_access_token_error import CreateAccessTokenErrorBody, create_access_token_error_mapper
from ..errors.delete_access_token_error import DeleteAccessTokenErrorBody, delete_access_token_error_mapper
from ..errors.list_access_tokens_error import ListAccessTokensErrorBody, list_access_tokens_error_mapper
from ..models.create_access_token_response import CreateAccessTokenResponse
from ..models.list_access_tokens_response import ListAccessTokensResponse
from ..models.v1_access_tokens_request import V1AccessTokensRequest, V1AccessTokensRequestDict
from ..models.v1_access_tokens_request_list_access_tokens import (
    V1AccessTokensRequestListAccessTokens,
    V1AccessTokensRequestListAccessTokensDict,
)
from ..server.server import Server


class AccessTokens:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccessTokensWithRawResponse(client, server, auth)

    def create_access_token(
        self,
        *,
        body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAccessTokenResponse:
        """Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a
        password. It is associated with your user identity for use across all spaces and projects in Amazon
        CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development
        environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can
        manage them in your user settings.For more information, see Managing personal access tokens in Amazon
        CodeCatalyst.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.create_access_token(body=body, request_options=request_options))

    def delete_access_token(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who
        created it.

        Args:
            id_: The ID of the personal access token to delete. You can find the IDs of all PATs associated with your
                Amazon Web Services Builder ID in a space by calling ListAccessTokens.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_access_token(id_, request_options=request_options))

    def list_access_tokens(
        self,
        *,
        body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccessTokensResponse:
        """Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs
        associated with your Amazon Web Services Builder ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.list_access_tokens(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccessTokensWithRawResponse:
        return self._with_raw_response


class AsyncAccessTokens:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccessTokensWithRawResponse(client, server, auth)

    async def create_access_token(
        self,
        *,
        body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAccessTokenResponse:
        """Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a
        password. It is associated with your user identity for use across all spaces and projects in Amazon
        CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development
        environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can
        manage them in your user settings.For more information, see Managing personal access tokens in Amazon
        CodeCatalyst.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.create_access_token(body=body, request_options=request_options))

    async def delete_access_token(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who
        created it.

        Args:
            id_: The ID of the personal access token to delete. You can find the IDs of all PATs associated with your
                Amazon Web Services Builder ID in a space by calling ListAccessTokens.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.delete_access_token(id_, request_options=request_options))

    async def list_access_tokens(
        self,
        *,
        body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccessTokensResponse:
        """Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs
        associated with your Amazon Web Services Builder ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.list_access_tokens(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccessTokensWithRawResponse:
        return self._with_raw_response


class AccessTokensWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_access_token(
        self,
        *,
        body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAccessTokenResponse, CreateAccessTokenErrorBody]:
        """Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a
        password. It is associated with your user identity for use across all spaces and projects in Amazon
        CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development
        environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can
        manage them in your user settings.For more information, see Managing personal access tokens in Amazon
        CodeCatalyst.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/accessTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AccessTokensRequest | V1AccessTokensRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAccessTokenResponse],
            error_mapper=create_access_token_error_mapper,
            request_options=request_options,
        )

    def delete_access_token(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccessTokenErrorBody]:
        """Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who
        created it.

        Args:
            id_: The ID of the personal access token to delete. You can find the IDs of all PATs associated with your
                Amazon Web Services Builder ID in a space by calling ListAccessTokens.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/accessTokens/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_access_token_error_mapper,
            request_options=request_options,
        )

    def list_access_tokens(
        self,
        *,
        body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccessTokensResponse, ListAccessTokensErrorBody]:
        """Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs
        associated with your Amazon Web Services Builder ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/accessTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccessTokensResponse],
            error_mapper=list_access_tokens_error_mapper,
            request_options=request_options,
        )


class AsyncAccessTokensWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_access_token(
        self,
        *,
        body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAccessTokenResponse, CreateAccessTokenErrorBody]:
        """Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a
        password. It is associated with your user identity for use across all spaces and projects in Amazon
        CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development
        environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can
        manage them in your user settings.For more information, see Managing personal access tokens in Amazon
        CodeCatalyst.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/accessTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AccessTokensRequest | V1AccessTokensRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAccessTokenResponse],
            error_mapper=create_access_token_error_mapper,
            request_options=request_options,
        )

    async def delete_access_token(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccessTokenErrorBody]:
        """Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who
        created it.

        Args:
            id_: The ID of the personal access token to delete. You can find the IDs of all PATs associated with your
                Amazon Web Services Builder ID in a space by calling ListAccessTokens.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/accessTokens/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_access_token_error_mapper,
            request_options=request_options,
        )

    async def list_access_tokens(
        self,
        *,
        body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccessTokensResponse, ListAccessTokensErrorBody]:
        """Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs
        associated with your Amazon Web Services Builder ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/accessTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccessTokensResponse],
            error_mapper=list_access_tokens_error_mapper,
            request_options=request_options,
        )
