from __future__ import annotations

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
from ..errors.list_dev_environment_sessions_error import (
    ListDevEnvironmentSessionsErrorBody,
    list_dev_environment_sessions_error_mapper,
)
from ..errors.start_dev_environment_session_error import (
    StartDevEnvironmentSessionErrorBody,
    start_dev_environment_session_error_mapper,
)
from ..errors.stop_dev_environment_session_error import (
    StopDevEnvironmentSessionErrorBody,
    stop_dev_environment_session_error_mapper,
)
from ..errors.verify_session_error import VerifySessionErrorBody, verify_session_error_mapper
from ..models.list_dev_environment_sessions_response import ListDevEnvironmentSessionsResponse
from ..models.start_dev_environment_session_response import StartDevEnvironmentSessionResponse
from ..models.stop_dev_environment_session_response import StopDevEnvironmentSessionResponse
from ..models.v1_spaces_projects_dev_environments_dev_environment_id_sessions_request import (
    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest,
    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_id_session_request import (
    V1SpacesProjectsDevEnvironmentsIdSessionRequest,
    V1SpacesProjectsDevEnvironmentsIdSessionRequestDict,
)
from ..models.verify_session_response import VerifySessionResponse
from ..server.server import Server


class Session:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionWithRawResponse(client, server, auth)

    def list_dev_environment_sessions(
        self,
        space_name: str,
        project_name: str,
        dev_environment_id: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
            | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDevEnvironmentSessionsResponse:
        """Retrieves a list of active sessions for a Dev Environment in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            dev_environment_id: The system-generated unique ID of the Dev Environment.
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
        return unwrap(
            self._with_raw_response.list_dev_environment_sessions(
                space_name, project_name, dev_environment_id, body=body, request_options=request_options
            ),
        )

    def start_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDevEnvironmentSessionResponse:
        """Starts a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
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
        return unwrap(
            self._with_raw_response.start_dev_environment_session(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    def stop_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopDevEnvironmentSessionResponse:
        """Stops a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments.
            session_id: The system-generated unique ID of the Dev Environment session. This ID is returned by
                StartDevEnvironmentSession.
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
            self._with_raw_response.stop_dev_environment_session(
                space_name, project_name, id_, session_id, request_options=request_options
            ),
        )

    def verify_session(self, *, request_options: RequestOptionsOrDict | None = None) -> VerifySessionResponse:
        """Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this
        returns the ID of the user in Amazon CodeCatalyst.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.verify_session(request_options=request_options))

    @property
    def with_raw_response(self) -> SessionWithRawResponse:
        return self._with_raw_response


class AsyncSession:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionWithRawResponse(client, server, auth)

    async def list_dev_environment_sessions(
        self,
        space_name: str,
        project_name: str,
        dev_environment_id: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
            | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDevEnvironmentSessionsResponse:
        """Retrieves a list of active sessions for a Dev Environment in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            dev_environment_id: The system-generated unique ID of the Dev Environment.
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
        return unwrap(
            await self._with_raw_response.list_dev_environment_sessions(
                space_name, project_name, dev_environment_id, body=body, request_options=request_options
            ),
        )

    async def start_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDevEnvironmentSessionResponse:
        """Starts a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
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
        return unwrap(
            await self._with_raw_response.start_dev_environment_session(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    async def stop_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopDevEnvironmentSessionResponse:
        """Stops a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments.
            session_id: The system-generated unique ID of the Dev Environment session. This ID is returned by
                StartDevEnvironmentSession.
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
            await self._with_raw_response.stop_dev_environment_session(
                space_name, project_name, id_, session_id, request_options=request_options
            ),
        )

    async def verify_session(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> VerifySessionResponse:
        """Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this
        returns the ID of the user in Amazon CodeCatalyst.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.verify_session(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSessionWithRawResponse:
        return self._with_raw_response


class SessionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_dev_environment_sessions(
        self,
        space_name: str,
        project_name: str,
        dev_environment_id: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
            | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessionsErrorBody]:
        """Retrieves a list of active sessions for a Dev Environment in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            dev_environment_id: The system-generated unique ID of the Dev Environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{devEnvironmentId}/sessions"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("devEnvironmentId", dev_environment_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
                    | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDevEnvironmentSessionsResponse],
            error_mapper=list_dev_environment_sessions_error_mapper,
            request_options=request_options,
        )

    def start_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSessionErrorBody]:
        """Starts a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsDevEnvironmentsIdSessionRequest
                    | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDevEnvironmentSessionResponse],
            error_mapper=start_dev_environment_session_error_mapper,
            request_options=request_options,
        )

    def stop_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSessionErrorBody]:
        """Stops a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments.
            session_id: The system-generated unique ID of the Dev Environment session. This ID is returned by
                StartDevEnvironmentSession.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session/{sessionId}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
                param[str]("sessionId", session_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopDevEnvironmentSessionResponse],
            error_mapper=stop_dev_environment_session_error_mapper,
            request_options=request_options,
        )

    def verify_session(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VerifySessionResponse, VerifySessionErrorBody]:
        """Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this
        returns the ID of the user in Amazon CodeCatalyst.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/session"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VerifySessionResponse],
            error_mapper=verify_session_error_mapper,
            request_options=request_options,
        )


class AsyncSessionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_dev_environment_sessions(
        self,
        space_name: str,
        project_name: str,
        dev_environment_id: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
            | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessionsErrorBody]:
        """Retrieves a list of active sessions for a Dev Environment in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            dev_environment_id: The system-generated unique ID of the Dev Environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{devEnvironmentId}/sessions"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("devEnvironmentId", dev_environment_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest
                    | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDevEnvironmentSessionsResponse],
            error_mapper=list_dev_environment_sessions_error_mapper,
            request_options=request_options,
        )

    async def start_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSessionErrorBody]:
        """Starts a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsDevEnvironmentsIdSessionRequest
                    | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDevEnvironmentSessionResponse],
            error_mapper=start_dev_environment_session_error_mapper,
            request_options=request_options,
        )

    async def stop_dev_environment_session(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSessionErrorBody]:
        """Stops a session for a specified Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments.
            session_id: The system-generated unique ID of the Dev Environment session. This ID is returned by
                StartDevEnvironmentSession.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session/{sessionId}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
                param[str]("sessionId", session_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopDevEnvironmentSessionResponse],
            error_mapper=stop_dev_environment_session_error_mapper,
            request_options=request_options,
        )

    async def verify_session(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[VerifySessionResponse, VerifySessionErrorBody]:
        """Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this
        returns the ID of the user in Amazon CodeCatalyst.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/session"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VerifySessionResponse],
            error_mapper=verify_session_error_mapper,
            request_options=request_options,
        )
