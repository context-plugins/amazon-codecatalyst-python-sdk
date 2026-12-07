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
from ..errors.create_dev_environment_error import CreateDevEnvironmentErrorBody, create_dev_environment_error_mapper
from ..errors.delete_dev_environment_error import DeleteDevEnvironmentErrorBody, delete_dev_environment_error_mapper
from ..errors.get_dev_environment_error import GetDevEnvironmentErrorBody, get_dev_environment_error_mapper
from ..errors.list_dev_environments_error import ListDevEnvironmentsErrorBody, list_dev_environments_error_mapper
from ..errors.update_dev_environment_error import UpdateDevEnvironmentErrorBody, update_dev_environment_error_mapper
from ..models.create_dev_environment_response import CreateDevEnvironmentResponse
from ..models.delete_dev_environment_response import DeleteDevEnvironmentResponse
from ..models.get_dev_environment_response import GetDevEnvironmentResponse
from ..models.list_dev_environments_response import ListDevEnvironmentsResponse
from ..models.update_dev_environment_response import UpdateDevEnvironmentResponse
from ..models.v1_spaces_dev_environments_request import (
    V1SpacesDevEnvironmentsRequest,
    V1SpacesDevEnvironmentsRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_id_request import (
    V1SpacesProjectsDevEnvironmentsIdRequest,
    V1SpacesProjectsDevEnvironmentsIdRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_request import (
    V1SpacesProjectsDevEnvironmentsRequest,
    V1SpacesProjectsDevEnvironmentsRequestDict,
)
from ..server.server import Server


class Devenvironments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DevenvironmentsWithRawResponse(client, server, auth)

    def create_dev_environment(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDevEnvironmentResponse:
        """Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to
        quickly work on the code stored in the source repositories of your project. When created in the Amazon
        CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and
        16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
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
            self._with_raw_response.create_dev_environment(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    def delete_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDevEnvironmentResponse:
        """Deletes a Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev
                Environment IDs, use ListDevEnvironments.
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
            self._with_raw_response.delete_dev_environment(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    def get_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDevEnvironmentResponse:
        """Returns information about a Dev Environment for a source repository in a project. Dev Environments are
        specific to the user who creates them.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment for which you want to view information. To
                retrieve a list of Dev Environment IDs, use ListDevEnvironments.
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
            self._with_raw_response.get_dev_environment(space_name, project_name, id_, request_options=request_options)
        )

    def list_dev_environments(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDevEnvironmentsResponse:
        """Retrieves a list of Dev Environments in a project.

        Args:
            space_name: The name of the space.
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
            self._with_raw_response.list_dev_environments(space_name, body=body, request_options=request_options)
        )

    def update_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDevEnvironmentResponse:
        """Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a
        restart.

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
            self._with_raw_response.update_dev_environment(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DevenvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncDevenvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDevenvironmentsWithRawResponse(client, server, auth)

    async def create_dev_environment(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDevEnvironmentResponse:
        """Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to
        quickly work on the code stored in the source repositories of your project. When created in the Amazon
        CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and
        16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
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
            await self._with_raw_response.create_dev_environment(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    async def delete_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDevEnvironmentResponse:
        """Deletes a Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev
                Environment IDs, use ListDevEnvironments.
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
            await self._with_raw_response.delete_dev_environment(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    async def get_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDevEnvironmentResponse:
        """Returns information about a Dev Environment for a source repository in a project. Dev Environments are
        specific to the user who creates them.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment for which you want to view information. To
                retrieve a list of Dev Environment IDs, use ListDevEnvironments.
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
            await self._with_raw_response.get_dev_environment(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    async def list_dev_environments(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDevEnvironmentsResponse:
        """Retrieves a list of Dev Environments in a project.

        Args:
            space_name: The name of the space.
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
            await self._with_raw_response.list_dev_environments(space_name, body=body, request_options=request_options)
        )

    async def update_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDevEnvironmentResponse:
        """Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a
        restart.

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
            await self._with_raw_response.update_dev_environment(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDevenvironmentsWithRawResponse:
        return self._with_raw_response


class DevenvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dev_environment(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironmentErrorBody]:
        """Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to
        quickly work on the code stored in the source repositories of your project. When created in the Amazon
        CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and
        16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDevEnvironmentResponse],
            error_mapper=create_dev_environment_error_mapper,
            request_options=request_options,
        )

    def delete_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironmentErrorBody]:
        """Deletes a Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev
                Environment IDs, use ListDevEnvironments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDevEnvironmentResponse],
            error_mapper=delete_dev_environment_error_mapper,
            request_options=request_options,
        )

    def get_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironmentErrorBody]:
        """Returns information about a Dev Environment for a source repository in a project. Dev Environments are
        specific to the user who creates them.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment for which you want to view information. To
                retrieve a list of Dev Environment IDs, use ListDevEnvironments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDevEnvironmentResponse],
            error_mapper=get_dev_environment_error_mapper,
            request_options=request_options,
        )

    def list_dev_environments(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironmentsErrorBody]:
        """Retrieves a list of Dev Environments in a project.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/devEnvironments"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDevEnvironmentsResponse],
            error_mapper=list_dev_environments_error_mapper,
            request_options=request_options,
        )

    def update_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironmentErrorBody]:
        """Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a
        restart.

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
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDevEnvironmentResponse],
            error_mapper=update_dev_environment_error_mapper,
            request_options=request_options,
        )


class AsyncDevenvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dev_environment(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironmentErrorBody]:
        """Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to
        quickly work on the code stored in the source repositories of your project. When created in the Amazon
        CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and
        16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDevEnvironmentResponse],
            error_mapper=create_dev_environment_error_mapper,
            request_options=request_options,
        )

    async def delete_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironmentErrorBody]:
        """Deletes a Dev Environment.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev
                Environment IDs, use ListDevEnvironments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDevEnvironmentResponse],
            error_mapper=delete_dev_environment_error_mapper,
            request_options=request_options,
        )

    async def get_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironmentErrorBody]:
        """Returns information about a Dev Environment for a source repository in a project. Dev Environments are
        specific to the user who creates them.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment for which you want to view information. To
                retrieve a list of Dev Environment IDs, use ListDevEnvironments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDevEnvironmentResponse],
            error_mapper=get_dev_environment_error_mapper,
            request_options=request_options,
        )

    async def list_dev_environments(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironmentsErrorBody]:
        """Retrieves a list of Dev Environments in a project.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/devEnvironments"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDevEnvironmentsResponse],
            error_mapper=list_dev_environments_error_mapper,
            request_options=request_options,
        )

    async def update_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironmentErrorBody]:
        """Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a
        restart.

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
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDevEnvironmentResponse],
            error_mapper=update_dev_environment_error_mapper,
            request_options=request_options,
        )
