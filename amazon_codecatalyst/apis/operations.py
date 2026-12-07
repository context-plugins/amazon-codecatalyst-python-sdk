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
from ..errors.get_workflow_error import GetWorkflowErrorBody, get_workflow_error_mapper
from ..errors.list_workflows_error import ListWorkflowsErrorBody, list_workflows_error_mapper
from ..models.get_workflow_response import GetWorkflowResponse
from ..models.list_workflows_response import ListWorkflowsResponse
from ..models.v1_spaces_projects_workflows_request import (
    V1SpacesProjectsWorkflowsRequest,
    V1SpacesProjectsWorkflowsRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_workflow(
        self, space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Returns information about a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows.
            project_name: The name of the project in the space.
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
            self._with_raw_response.get_workflow(space_name, id_, project_name, request_options=request_options)
        )

    def list_workflows(
        self,
        space_name: str,
        project_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Retrieves a list of workflows in a specified project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            next_token: A token returned from a call to this API to indicate the next batch of results to return, if
                any.
            max_results: The maximum number of results to show in a single call to this API. If the number of results is
                larger than the number you specified, the response will include a NextToken element, which you can use
                to obtain additional results.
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
            self._with_raw_response.list_workflows(
                space_name,
                project_name,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_workflow(
        self, space_name: str, id_: str, project_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Returns information about a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows.
            project_name: The name of the project in the space.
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
            await self._with_raw_response.get_workflow(space_name, id_, project_name, request_options=request_options)
        )

    async def list_workflows(
        self,
        space_name: str,
        project_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Retrieves a list of workflows in a specified project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            next_token: A token returned from a call to this API to indicate the next batch of results to return, if
                any.
            max_results: The maximum number of results to show in a single call to this API. If the number of results is
                larger than the number you specified, the response will include a NextToken element, which you can use
                to obtain additional results.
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
            await self._with_raw_response.list_workflows(
                space_name,
                project_name,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_workflow(
        self, space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Returns information about a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows.
            project_name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflows/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("id", id_),
                param[str]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    def list_workflows(
        self,
        space_name: str,
        project_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Retrieves a list of workflows in a specified project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            next_token: A token returned from a call to this API to indicate the next batch of results to return, if
                any.
            max_results: The maximum number of results to show in a single call to this API. If the number of results is
                larger than the number you specified, the response will include a NextToken element, which you can use
                to obtain additional results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflows"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_workflow(
        self, space_name: str, id_: str, project_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Returns information about a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows.
            project_name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflows/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("id", id_),
                param[str]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_workflows(
        self,
        space_name: str,
        project_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Retrieves a list of workflows in a specified project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            next_token: A token returned from a call to this API to indicate the next batch of results to return, if
                any.
            max_results: The maximum number of results to show in a single call to this API. If the number of results is
                larger than the number you specified, the response will include a NextToken element, which you can use
                to obtain additional results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflows"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )
