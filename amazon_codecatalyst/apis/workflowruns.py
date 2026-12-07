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
from ..errors.get_workflow_run_error import GetWorkflowRunErrorBody, get_workflow_run_error_mapper
from ..errors.list_workflow_runs_error import ListWorkflowRunsErrorBody, list_workflow_runs_error_mapper
from ..errors.start_workflow_run_error import StartWorkflowRunErrorBody, start_workflow_run_error_mapper
from ..models.get_workflow_run_response import GetWorkflowRunResponse
from ..models.list_workflow_runs_response import ListWorkflowRunsResponse
from ..models.start_workflow_run_response import StartWorkflowRunResponse
from ..models.v1_spaces_projects_workflow_runs_request import (
    V1SpacesProjectsWorkflowRunsRequest,
    V1SpacesProjectsWorkflowRunsRequestDict,
)
from ..models.v1_spaces_projects_workflow_runs_request_list_workflow_runs import (
    V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns,
    V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict,
)
from ..server.server import Server


class Workflowruns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkflowrunsWithRawResponse(client, server, auth)

    def get_workflow_run(
        self, space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowRunResponse:
        """Returns information about a specified run of a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns.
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
            self._with_raw_response.get_workflow_run(space_name, id_, project_name, request_options=request_options)
        )

    def list_workflow_runs(
        self,
        space_name: str,
        project_name: str,
        *,
        workflow_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
            | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowRunsResponse:
        """Retrieves a list of workflow runs of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows.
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
            self._with_raw_response.list_workflow_runs(
                space_name,
                project_name,
                workflow_id=workflow_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def start_workflow_run(
        self,
        space_name: str,
        project_name: str,
        workflow_id: str,
        *,
        body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartWorkflowRunResponse:
        """Begins a run of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use
                ListWorkflows.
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
            self._with_raw_response.start_workflow_run(
                space_name, project_name, workflow_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkflowrunsWithRawResponse:
        return self._with_raw_response


class AsyncWorkflowruns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkflowrunsWithRawResponse(client, server, auth)

    async def get_workflow_run(
        self, space_name: str, id_: str, project_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowRunResponse:
        """Returns information about a specified run of a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns.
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
            await self._with_raw_response.get_workflow_run(
                space_name, id_, project_name, request_options=request_options
            ),
        )

    async def list_workflow_runs(
        self,
        space_name: str,
        project_name: str,
        *,
        workflow_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
            | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowRunsResponse:
        """Retrieves a list of workflow runs of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows.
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
            await self._with_raw_response.list_workflow_runs(
                space_name,
                project_name,
                workflow_id=workflow_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def start_workflow_run(
        self,
        space_name: str,
        project_name: str,
        workflow_id: str,
        *,
        body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartWorkflowRunResponse:
        """Begins a run of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use
                ListWorkflows.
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
            await self._with_raw_response.start_workflow_run(
                space_name, project_name, workflow_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkflowrunsWithRawResponse:
        return self._with_raw_response


class WorkflowrunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_workflow_run(
        self, space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowRunResponse, GetWorkflowRunErrorBody]:
        """Returns information about a specified run of a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns.
            project_name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("id", id_),
                param[str]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowRunResponse],
            error_mapper=get_workflow_run_error_mapper,
            request_options=request_options,
        )

    def list_workflow_runs(
        self,
        space_name: str,
        project_name: str,
        *,
        workflow_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
            | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowRunsResponse, ListWorkflowRunsErrorBody]:
        """Retrieves a list of workflow runs of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows.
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
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[
                param[str | None]("workflowId", workflow_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
                    | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowRunsResponse],
            error_mapper=list_workflow_runs_error_mapper,
            request_options=request_options,
        )

    def start_workflow_run(
        self,
        space_name: str,
        project_name: str,
        workflow_id: str,
        *,
        body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWorkflowRunResponse, StartWorkflowRunErrorBody]:
        """Begins a run of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use
                ListWorkflows.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[param[str]("workflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartWorkflowRunResponse],
            error_mapper=start_workflow_run_error_mapper,
            request_options=request_options,
        )


class AsyncWorkflowrunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_workflow_run(
        self, space_name: str, id_: str, project_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowRunResponse, GetWorkflowRunErrorBody]:
        """Returns information about a specified run of a workflow.

        Args:
            space_name: The name of the space.
            id_: The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns.
            project_name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns/{id}"),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("id", id_),
                param[str]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowRunResponse],
            error_mapper=get_workflow_run_error_mapper,
            request_options=request_options,
        )

    async def list_workflow_runs(
        self,
        space_name: str,
        project_name: str,
        *,
        workflow_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
            | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowRunsResponse, ListWorkflowRunsErrorBody]:
        """Retrieves a list of workflow runs of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows.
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
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[
                param[str | None]("workflowId", workflow_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns
                    | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowRunsResponse],
            error_mapper=list_workflow_runs_error_mapper,
            request_options=request_options,
        )

    async def start_workflow_run(
        self,
        space_name: str,
        project_name: str,
        workflow_id: str,
        *,
        body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWorkflowRunResponse, StartWorkflowRunErrorBody]:
        """Begins a run of a specified workflow.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            workflow_id: The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use
                ListWorkflows.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/workflowRuns"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            query_params=[param[str]("workflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartWorkflowRunResponse],
            error_mapper=start_workflow_run_error_mapper,
            request_options=request_options,
        )
