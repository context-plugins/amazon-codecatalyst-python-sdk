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
from ..errors.create_dev_environment2_error import CreateDevEnvironment2ErrorBody, create_dev_environment2_error_mapper
from ..errors.create_project_error import CreateProjectErrorBody, create_project_error_mapper
from ..errors.create_source_repository_branch_error import (
    CreateSourceRepositoryBranchErrorBody,
    create_source_repository_branch_error_mapper,
)
from ..errors.create_source_repository_error import (
    CreateSourceRepositoryErrorBody,
    create_source_repository_error_mapper,
)
from ..errors.delete_dev_environment2_error import DeleteDevEnvironment2ErrorBody, delete_dev_environment2_error_mapper
from ..errors.delete_project_error import DeleteProjectErrorBody, delete_project_error_mapper
from ..errors.delete_source_repository_error import (
    DeleteSourceRepositoryErrorBody,
    delete_source_repository_error_mapper,
)
from ..errors.delete_space_error import DeleteSpaceErrorBody, delete_space_error_mapper
from ..errors.get_dev_environment2_error import GetDevEnvironment2ErrorBody, get_dev_environment2_error_mapper
from ..errors.get_project_error import GetProjectErrorBody, get_project_error_mapper
from ..errors.get_source_repository_clone_urls_error import (
    GetSourceRepositoryCloneUrlsErrorBody,
    get_source_repository_clone_urls_error_mapper,
)
from ..errors.get_source_repository_error import GetSourceRepositoryErrorBody, get_source_repository_error_mapper
from ..errors.get_space_error import GetSpaceErrorBody, get_space_error_mapper
from ..errors.get_subscription_error import GetSubscriptionErrorBody, get_subscription_error_mapper
from ..errors.list_dev_environment_sessions2_error import (
    ListDevEnvironmentSessions2ErrorBody,
    list_dev_environment_sessions2_error_mapper,
)
from ..errors.list_dev_environments2_error import ListDevEnvironments2ErrorBody, list_dev_environments2_error_mapper
from ..errors.list_event_logs_error import ListEventLogsErrorBody, list_event_logs_error_mapper
from ..errors.list_projects_error import ListProjectsErrorBody, list_projects_error_mapper
from ..errors.list_source_repositories_error import (
    ListSourceRepositoriesErrorBody,
    list_source_repositories_error_mapper,
)
from ..errors.list_source_repository_branches_error import (
    ListSourceRepositoryBranchesErrorBody,
    list_source_repository_branches_error_mapper,
)
from ..errors.list_spaces_error import ListSpacesErrorBody, list_spaces_error_mapper
from ..errors.start_dev_environment_error import StartDevEnvironmentErrorBody, start_dev_environment_error_mapper
from ..errors.start_dev_environment_session2_error import (
    StartDevEnvironmentSession2ErrorBody,
    start_dev_environment_session2_error_mapper,
)
from ..errors.stop_dev_environment_error import StopDevEnvironmentErrorBody, stop_dev_environment_error_mapper
from ..errors.stop_dev_environment_session2_error import (
    StopDevEnvironmentSession2ErrorBody,
    stop_dev_environment_session2_error_mapper,
)
from ..errors.update_dev_environment2_error import UpdateDevEnvironment2ErrorBody, update_dev_environment2_error_mapper
from ..errors.update_project_error import UpdateProjectErrorBody, update_project_error_mapper
from ..errors.update_space_error import UpdateSpaceErrorBody, update_space_error_mapper
from ..models.create_dev_environment_response import CreateDevEnvironmentResponse
from ..models.create_project_response import CreateProjectResponse
from ..models.create_source_repository_branch_response import CreateSourceRepositoryBranchResponse
from ..models.create_source_repository_response import CreateSourceRepositoryResponse
from ..models.delete_dev_environment_response import DeleteDevEnvironmentResponse
from ..models.delete_project_response import DeleteProjectResponse
from ..models.delete_source_repository_response import DeleteSourceRepositoryResponse
from ..models.delete_space_response import DeleteSpaceResponse
from ..models.get_dev_environment_response import GetDevEnvironmentResponse
from ..models.get_project_response import GetProjectResponse
from ..models.get_source_repository_clone_urls_response import GetSourceRepositoryCloneUrlsResponse
from ..models.get_source_repository_response import GetSourceRepositoryResponse
from ..models.get_space_response import GetSpaceResponse
from ..models.get_subscription_response import GetSubscriptionResponse
from ..models.list_dev_environment_sessions_response import ListDevEnvironmentSessionsResponse
from ..models.list_dev_environments_response import ListDevEnvironmentsResponse
from ..models.list_event_logs_response import ListEventLogsResponse
from ..models.list_projects_response import ListProjectsResponse
from ..models.list_source_repositories_response import ListSourceRepositoriesResponse
from ..models.list_source_repository_branches_response import ListSourceRepositoryBranchesResponse
from ..models.list_spaces_response import ListSpacesResponse
from ..models.start_dev_environment_response import StartDevEnvironmentResponse
from ..models.start_dev_environment_session_response import StartDevEnvironmentSessionResponse
from ..models.stop_dev_environment_response import StopDevEnvironmentResponse
from ..models.stop_dev_environment_session_response import StopDevEnvironmentSessionResponse
from ..models.update_dev_environment_response import UpdateDevEnvironmentResponse
from ..models.update_project_response import UpdateProjectResponse
from ..models.update_space_response import UpdateSpaceResponse
from ..models.v1_spaces_dev_environments_request import (
    V1SpacesDevEnvironmentsRequest,
    V1SpacesDevEnvironmentsRequestDict,
)
from ..models.v1_spaces_event_logs_request import V1SpacesEventLogsRequest, V1SpacesEventLogsRequestDict
from ..models.v1_spaces_projects_dev_environments_dev_environment_id_sessions_request import (
    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest,
    V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_id_request import (
    V1SpacesProjectsDevEnvironmentsIdRequest,
    V1SpacesProjectsDevEnvironmentsIdRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_id_session_request import (
    V1SpacesProjectsDevEnvironmentsIdSessionRequest,
    V1SpacesProjectsDevEnvironmentsIdSessionRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_id_start_request import (
    V1SpacesProjectsDevEnvironmentsIdStartRequest,
    V1SpacesProjectsDevEnvironmentsIdStartRequestDict,
)
from ..models.v1_spaces_projects_dev_environments_request import (
    V1SpacesProjectsDevEnvironmentsRequest,
    V1SpacesProjectsDevEnvironmentsRequestDict,
)
from ..models.v1_spaces_projects_request import V1SpacesProjectsRequest, V1SpacesProjectsRequestDict
from ..models.v1_spaces_projects_request_list_projects import (
    V1SpacesProjectsRequestListProjects,
    V1SpacesProjectsRequestListProjectsDict,
)
from ..models.v1_spaces_projects_request_update_project import (
    V1SpacesProjectsRequestUpdateProject,
    V1SpacesProjectsRequestUpdateProjectDict,
)
from ..models.v1_spaces_projects_source_repositories_name_request import (
    V1SpacesProjectsSourceRepositoriesNameRequest,
    V1SpacesProjectsSourceRepositoriesNameRequestDict,
)
from ..models.v1_spaces_projects_source_repositories_request import (
    V1SpacesProjectsSourceRepositoriesRequest,
    V1SpacesProjectsSourceRepositoriesRequestDict,
)
from ..models.v1_spaces_projects_source_repositories_source_repository_name_branches_name_request import (
    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest,
    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict,
)
from ..models.v1_spaces_projects_source_repositories_source_repository_name_branches_request import (
    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest,
    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict,
)
from ..models.v1_spaces_request import V1SpacesRequest, V1SpacesRequestDict
from ..models.v1_spaces_request_list_spaces import V1SpacesRequestListSpaces, V1SpacesRequestListSpacesDict
from ..server.server import Server


class Spaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpacesWithRawResponse(client, server, auth)

    def create_dev_environment2(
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
            self._with_raw_response.create_dev_environment2(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    def create_project(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProjectResponse:
        """Creates a project in a specified space.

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
        return unwrap(self._with_raw_response.create_project(space_name, body=body, request_options=request_options))

    def create_source_repository(
        self,
        space_name: str,
        project_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSourceRepositoryResponse:
        """Creates an empty Git-based source repository in a specified project. The repository is created with an
        initial empty commit with a default branch named main.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository. For more information about name requirements, see Quotas for source
                repositories.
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
            self._with_raw_response.create_source_repository(
                space_name, project_name, name, body=body, request_options=request_options
            ),
        )

    def create_source_repository_branch(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSourceRepositoryBranchResponse:
        """Creates a branch in a specified source repository in Amazon CodeCatalyst. This API only creates a branch in a
        source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked
        repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the repository where you want to create a branch.
            name: The name for the branch you're creating.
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
            self._with_raw_response.create_source_repository_branch(
                space_name, project_name, source_repository_name, name, body=body, request_options=request_options
            ),
        )

    def delete_dev_environment2(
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
            self._with_raw_response.delete_dev_environment2(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    def delete_project(
        self, space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteProjectResponse:
        """Deletes a project in a space.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space. To retrieve a list of project names, use ListProjects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_project(space_name, name, request_options=request_options))

    def delete_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSourceRepositoryResponse:
        """Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It
        can only be used to delete a Amazon CodeCatalyst source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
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
            self._with_raw_response.delete_source_repository(
                space_name, project_name, name, request_options=request_options
            ),
        )

    def delete_space(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteSpaceResponse:
        """Deletes a space. Deleting a space cannot be undone. Additionally, since space names must be unique across
        Amazon CodeCatalyst, you cannot reuse names of deleted spaces.

        Args:
            name: The name of the space. To retrieve a list of space names, use ListSpaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_space(name, request_options=request_options))

    def get_dev_environment2(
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
            self._with_raw_response.get_dev_environment2(space_name, project_name, id_, request_options=request_options)
        )

    def get_project(
        self, space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProjectResponse:
        """Returns information about a project.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.get_project(space_name, name, request_options=request_options))

    def get_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSourceRepositoryResponse:
        """Returns information about a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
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
            self._with_raw_response.get_source_repository(
                space_name, project_name, name, request_options=request_options
            ),
        )

    def get_source_repository_clone_urls(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSourceRepositoryCloneUrlsResponse:
        """Returns information about the URLs that can be used with a Git client to clone a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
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
            self._with_raw_response.get_source_repository_clone_urls(
                space_name, project_name, source_repository_name, request_options=request_options
            ),
        )

    def get_space(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSpaceResponse:
        """Returns information about an space.

        Args:
            name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.get_space(name, request_options=request_options))

    def get_subscription(
        self, space_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSubscriptionResponse:
        """Returns information about the Amazon Web Services account used for billing purposes and the billing plan for
        the space.

        Args:
            space_name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.get_subscription(space_name, request_options=request_options))

    def list_dev_environment_sessions2(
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
            self._with_raw_response.list_dev_environment_sessions2(
                space_name, project_name, dev_environment_id, body=body, request_options=request_options
            ),
        )

    def list_dev_environments2(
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
            self._with_raw_response.list_dev_environments2(space_name, body=body, request_options=request_options)
        )

    def list_event_logs(
        self,
        space_name: str,
        *,
        body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventLogsResponse:
        """Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit
        user and system activity in a space. For more information, see Monitoring in the Amazon CodeCatalyst User Guide.
        ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of
        management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event
        history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more
        information, see Working with CloudTrail Event History and Working with CloudTrail trails.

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
        return unwrap(self._with_raw_response.list_event_logs(space_name, body=body, request_options=request_options))

    def list_projects(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProjectsResponse:
        """Retrieves a list of projects.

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
        return unwrap(self._with_raw_response.list_projects(space_name, body=body, request_options=request_options))

    def list_source_repositories(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSourceRepositoriesResponse:
        """Retrieves a list of source repositories in a project.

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
            self._with_raw_response.list_source_repositories(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    def list_source_repository_branches(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSourceRepositoryBranchesResponse:
        """Retrieves a list of branches in a specified source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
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
            self._with_raw_response.list_source_repository_branches(
                space_name, project_name, source_repository_name, body=body, request_options=request_options
            ),
        )

    def list_spaces(
        self,
        *,
        body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSpacesResponse:
        """Retrieves a list of spaces.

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
        return unwrap(self._with_raw_response.list_spaces(body=body, request_options=request_options))

    def start_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDevEnvironmentResponse:
        """Starts a specified Dev Environment and puts it into an active state.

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
            self._with_raw_response.start_dev_environment(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    def start_dev_environment_session2(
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
            self._with_raw_response.start_dev_environment_session2(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    def stop_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopDevEnvironmentResponse:
        """Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not
        consume compute minutes.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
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
            self._with_raw_response.stop_dev_environment(space_name, project_name, id_, request_options=request_options)
        )

    def stop_dev_environment_session2(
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
            self._with_raw_response.stop_dev_environment_session2(
                space_name, project_name, id_, session_id, request_options=request_options
            ),
        )

    def update_dev_environment2(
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
            self._with_raw_response.update_dev_environment2(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    def update_project(
        self,
        space_name: str,
        name: str,
        *,
        body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProjectResponse:
        """Changes one or more values for a project.

        Args:
            space_name: The name of the space.
            name: The name of the project.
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
            self._with_raw_response.update_project(space_name, name, body=body, request_options=request_options)
        )

    def update_space(
        self,
        name: str,
        *,
        body: V1SpacesRequest | V1SpacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSpaceResponse:
        """Changes one or more values for a space.

        Args:
            name: The name of the space.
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
        return unwrap(self._with_raw_response.update_space(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SpacesWithRawResponse:
        return self._with_raw_response


class AsyncSpaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpacesWithRawResponse(client, server, auth)

    async def create_dev_environment2(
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
            await self._with_raw_response.create_dev_environment2(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    async def create_project(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProjectResponse:
        """Creates a project in a specified space.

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
            await self._with_raw_response.create_project(space_name, body=body, request_options=request_options)
        )

    async def create_source_repository(
        self,
        space_name: str,
        project_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSourceRepositoryResponse:
        """Creates an empty Git-based source repository in a specified project. The repository is created with an
        initial empty commit with a default branch named main.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository. For more information about name requirements, see Quotas for source
                repositories.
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
            await self._with_raw_response.create_source_repository(
                space_name, project_name, name, body=body, request_options=request_options
            ),
        )

    async def create_source_repository_branch(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSourceRepositoryBranchResponse:
        """Creates a branch in a specified source repository in Amazon CodeCatalyst. This API only creates a branch in a
        source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked
        repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the repository where you want to create a branch.
            name: The name for the branch you're creating.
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
            await self._with_raw_response.create_source_repository_branch(
                space_name, project_name, source_repository_name, name, body=body, request_options=request_options
            ),
        )

    async def delete_dev_environment2(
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
            await self._with_raw_response.delete_dev_environment2(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    async def delete_project(
        self, space_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteProjectResponse:
        """Deletes a project in a space.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space. To retrieve a list of project names, use ListProjects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.delete_project(space_name, name, request_options=request_options))

    async def delete_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSourceRepositoryResponse:
        """Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It
        can only be used to delete a Amazon CodeCatalyst source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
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
            await self._with_raw_response.delete_source_repository(
                space_name, project_name, name, request_options=request_options
            ),
        )

    async def delete_space(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSpaceResponse:
        """Deletes a space. Deleting a space cannot be undone. Additionally, since space names must be unique across
        Amazon CodeCatalyst, you cannot reuse names of deleted spaces.

        Args:
            name: The name of the space. To retrieve a list of space names, use ListSpaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.delete_space(name, request_options=request_options))

    async def get_dev_environment2(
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
            await self._with_raw_response.get_dev_environment2(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    async def get_project(
        self, space_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetProjectResponse:
        """Returns information about a project.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.get_project(space_name, name, request_options=request_options))

    async def get_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSourceRepositoryResponse:
        """Returns information about a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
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
            await self._with_raw_response.get_source_repository(
                space_name, project_name, name, request_options=request_options
            ),
        )

    async def get_source_repository_clone_urls(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSourceRepositoryCloneUrlsResponse:
        """Returns information about the URLs that can be used with a Git client to clone a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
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
            await self._with_raw_response.get_source_repository_clone_urls(
                space_name, project_name, source_repository_name, request_options=request_options
            ),
        )

    async def get_space(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSpaceResponse:
        """Returns information about an space.

        Args:
            name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.get_space(name, request_options=request_options))

    async def get_subscription(
        self, space_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSubscriptionResponse:
        """Returns information about the Amazon Web Services account used for billing purposes and the billing plan for
        the space.

        Args:
            space_name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.get_subscription(space_name, request_options=request_options))

    async def list_dev_environment_sessions2(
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
            await self._with_raw_response.list_dev_environment_sessions2(
                space_name, project_name, dev_environment_id, body=body, request_options=request_options
            ),
        )

    async def list_dev_environments2(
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
            await self._with_raw_response.list_dev_environments2(space_name, body=body, request_options=request_options)
        )

    async def list_event_logs(
        self,
        space_name: str,
        *,
        body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventLogsResponse:
        """Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit
        user and system activity in a space. For more information, see Monitoring in the Amazon CodeCatalyst User Guide.
        ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of
        management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event
        history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more
        information, see Working with CloudTrail Event History and Working with CloudTrail trails.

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
            await self._with_raw_response.list_event_logs(space_name, body=body, request_options=request_options)
        )

    async def list_projects(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProjectsResponse:
        """Retrieves a list of projects.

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
            await self._with_raw_response.list_projects(space_name, body=body, request_options=request_options)
        )

    async def list_source_repositories(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSourceRepositoriesResponse:
        """Retrieves a list of source repositories in a project.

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
            await self._with_raw_response.list_source_repositories(
                space_name, project_name, body=body, request_options=request_options
            ),
        )

    async def list_source_repository_branches(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSourceRepositoryBranchesResponse:
        """Retrieves a list of branches in a specified source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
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
            await self._with_raw_response.list_source_repository_branches(
                space_name, project_name, source_repository_name, body=body, request_options=request_options
            ),
        )

    async def list_spaces(
        self,
        *,
        body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSpacesResponse:
        """Retrieves a list of spaces.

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
        return unwrap(await self._with_raw_response.list_spaces(body=body, request_options=request_options))

    async def start_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDevEnvironmentResponse:
        """Starts a specified Dev Environment and puts it into an active state.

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
            await self._with_raw_response.start_dev_environment(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    async def start_dev_environment_session2(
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
            await self._with_raw_response.start_dev_environment_session2(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    async def stop_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopDevEnvironmentResponse:
        """Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not
        consume compute minutes.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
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
            await self._with_raw_response.stop_dev_environment(
                space_name, project_name, id_, request_options=request_options
            ),
        )

    async def stop_dev_environment_session2(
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
            await self._with_raw_response.stop_dev_environment_session2(
                space_name, project_name, id_, session_id, request_options=request_options
            ),
        )

    async def update_dev_environment2(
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
            await self._with_raw_response.update_dev_environment2(
                space_name, project_name, id_, body=body, request_options=request_options
            ),
        )

    async def update_project(
        self,
        space_name: str,
        name: str,
        *,
        body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProjectResponse:
        """Changes one or more values for a project.

        Args:
            space_name: The name of the space.
            name: The name of the project.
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
            await self._with_raw_response.update_project(space_name, name, body=body, request_options=request_options)
        )

    async def update_space(
        self,
        name: str,
        *,
        body: V1SpacesRequest | V1SpacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSpaceResponse:
        """Changes one or more values for a space.

        Args:
            name: The name of the space.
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
        return unwrap(await self._with_raw_response.update_space(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSpacesWithRawResponse:
        return self._with_raw_response


class SpacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dev_environment2(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironment2ErrorBody]:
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
            error_mapper=create_dev_environment2_error_mapper,
            request_options=request_options,
        )

    def create_project(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectResponse, CreateProjectErrorBody]:
        """Creates a project in a specified space.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProjectResponse],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    def create_source_repository(
        self,
        space_name: str,
        project_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSourceRepositoryResponse, CreateSourceRepositoryErrorBody]:
        """Creates an empty Git-based source repository in a specified project. The repository is created with an
        initial empty commit with a default branch named main.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository. For more information about name requirements, see Quotas for source
                repositories.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSourceRepositoryResponse],
            error_mapper=create_source_repository_error_mapper,
            request_options=request_options,
        )

    def create_source_repository_branch(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSourceRepositoryBranchResponse, CreateSourceRepositoryBranchErrorBody]:
        """Creates a branch in a specified source repository in Amazon CodeCatalyst. This API only creates a branch in a
        source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked
        repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the repository where you want to create a branch.
            name: The name for the branch you're creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches/{name}",
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
                    | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSourceRepositoryBranchResponse],
            error_mapper=create_source_repository_branch_error_mapper,
            request_options=request_options,
        )

    def delete_dev_environment2(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironment2ErrorBody]:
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
            error_mapper=delete_dev_environment2_error_mapper,
            request_options=request_options,
        )

    def delete_project(
        self, space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]:
        """Deletes a project in a space.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space. To retrieve a list of project names, use ListProjects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProjectResponse],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    def delete_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSourceRepositoryResponse, DeleteSourceRepositoryErrorBody]:
        """Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It
        can only be used to delete a Amazon CodeCatalyst source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSourceRepositoryResponse],
            error_mapper=delete_source_repository_error_mapper,
            request_options=request_options,
        )

    def delete_space(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSpaceResponse, DeleteSpaceErrorBody]:
        """Deletes a space. Deleting a space cannot be undone. Additionally, since space names must be unique across
        Amazon CodeCatalyst, you cannot reuse names of deleted spaces.

        Args:
            name: The name of the space. To retrieve a list of space names, use ListSpaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSpaceResponse],
            error_mapper=delete_space_error_mapper,
            request_options=request_options,
        )

    def get_dev_environment2(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironment2ErrorBody]:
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
            error_mapper=get_dev_environment2_error_mapper,
            request_options=request_options,
        )

    def get_project(
        self, space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectResponse, GetProjectErrorBody]:
        """Returns information about a project.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProjectResponse],
            error_mapper=get_project_error_mapper,
            request_options=request_options,
        )

    def get_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSourceRepositoryResponse, GetSourceRepositoryErrorBody]:
        """Returns information about a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSourceRepositoryResponse],
            error_mapper=get_source_repository_error_mapper,
            request_options=request_options,
        )

    def get_source_repository_clone_urls(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSourceRepositoryCloneUrlsResponse, GetSourceRepositoryCloneUrlsErrorBody]:
        """Returns information about the URLs that can be used with a Git client to clone a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/cloneUrls"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSourceRepositoryCloneUrlsResponse],
            error_mapper=get_source_repository_clone_urls_error_mapper,
            request_options=request_options,
        )

    def get_space(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSpaceResponse, GetSpaceErrorBody]:
        """Returns information about an space.

        Args:
            name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSpaceResponse],
            error_mapper=get_space_error_mapper,
            request_options=request_options,
        )

    def get_subscription(
        self, space_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionResponse, GetSubscriptionErrorBody]:
        """Returns information about the Amazon Web Services account used for billing purposes and the billing plan for
        the space.

        Args:
            space_name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/subscription"),
            path_params=[param[str]("spaceName", space_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionResponse],
            error_mapper=get_subscription_error_mapper,
            request_options=request_options,
        )

    def list_dev_environment_sessions2(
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
    ) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessions2ErrorBody]:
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
            error_mapper=list_dev_environment_sessions2_error_mapper,
            request_options=request_options,
        )

    def list_dev_environments2(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironments2ErrorBody]:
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
            error_mapper=list_dev_environments2_error_mapper,
            request_options=request_options,
        )

    def list_event_logs(
        self,
        space_name: str,
        *,
        body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventLogsResponse, ListEventLogsErrorBody]:
        """Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit
        user and system activity in a space. For more information, see Monitoring in the Amazon CodeCatalyst User Guide.
        ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of
        management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event
        history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more
        information, see Working with CloudTrail Event History and Working with CloudTrail trails.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/eventLogs"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventLogsResponse],
            error_mapper=list_event_logs_error_mapper,
            request_options=request_options,
        )

    def list_projects(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsResponse, ListProjectsErrorBody]:
        """Retrieves a list of projects.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProjectsResponse],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    def list_source_repositories(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceRepositoriesResponse, ListSourceRepositoriesErrorBody]:
        """Retrieves a list of source repositories in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSourceRepositoriesResponse],
            error_mapper=list_source_repositories_error_mapper,
            request_options=request_options,
        )

    def list_source_repository_branches(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceRepositoryBranchesResponse, ListSourceRepositoryBranchesErrorBody]:
        """Retrieves a list of branches in a specified source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
                    | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSourceRepositoryBranchesResponse],
            error_mapper=list_source_repository_branches_error_mapper,
            request_options=request_options,
        )

    def list_spaces(
        self,
        *,
        body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSpacesResponse, ListSpacesErrorBody]:
        """Retrieves a list of spaces.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSpacesResponse],
            error_mapper=list_spaces_error_mapper,
            request_options=request_options,
        )

    def start_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentResponse, StartDevEnvironmentErrorBody]:
        """Starts a specified Dev Environment and puts it into an active state.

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
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/start"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDevEnvironmentResponse],
            error_mapper=start_dev_environment_error_mapper,
            request_options=request_options,
        )

    def start_dev_environment_session2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSession2ErrorBody]:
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
            error_mapper=start_dev_environment_session2_error_mapper,
            request_options=request_options,
        )

    def stop_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopDevEnvironmentResponse, StopDevEnvironmentErrorBody]:
        """Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not
        consume compute minutes.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/stop"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopDevEnvironmentResponse],
            error_mapper=stop_dev_environment_error_mapper,
            request_options=request_options,
        )

    def stop_dev_environment_session2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSession2ErrorBody]:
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
            error_mapper=stop_dev_environment_session2_error_mapper,
            request_options=request_options,
        )

    def update_dev_environment2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironment2ErrorBody]:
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
            error_mapper=update_dev_environment2_error_mapper,
            request_options=request_options,
        )

    def update_project(
        self,
        space_name: str,
        name: str,
        *,
        body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]:
        """Changes one or more values for a project.

        Args:
            space_name: The name of the space.
            name: The name of the project.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProjectResponse],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )

    def update_space(
        self,
        name: str,
        *,
        body: V1SpacesRequest | V1SpacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSpaceResponse, UpdateSpaceErrorBody]:
        """Changes one or more values for a space.

        Args:
            name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesRequest | V1SpacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSpaceResponse],
            error_mapper=update_space_error_mapper,
            request_options=request_options,
        )


class AsyncSpacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dev_environment2(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironment2ErrorBody]:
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
            error_mapper=create_dev_environment2_error_mapper,
            request_options=request_options,
        )

    async def create_project(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectResponse, CreateProjectErrorBody]:
        """Creates a project in a specified space.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProjectResponse],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    async def create_source_repository(
        self,
        space_name: str,
        project_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSourceRepositoryResponse, CreateSourceRepositoryErrorBody]:
        """Creates an empty Git-based source repository in a specified project. The repository is created with an
        initial empty commit with a default branch named main.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository. For more information about name requirements, see Quotas for source
                repositories.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSourceRepositoryResponse],
            error_mapper=create_source_repository_error_mapper,
            request_options=request_options,
        )

    async def create_source_repository_branch(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSourceRepositoryBranchResponse, CreateSourceRepositoryBranchErrorBody]:
        """Creates a branch in a specified source repository in Amazon CodeCatalyst. This API only creates a branch in a
        source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked
        repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the repository where you want to create a branch.
            name: The name for the branch you're creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches/{name}",
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest
                    | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSourceRepositoryBranchResponse],
            error_mapper=create_source_repository_branch_error_mapper,
            request_options=request_options,
        )

    async def delete_dev_environment2(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironment2ErrorBody]:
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
            error_mapper=delete_dev_environment2_error_mapper,
            request_options=request_options,
        )

    async def delete_project(
        self, space_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]:
        """Deletes a project in a space.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space. To retrieve a list of project names, use ListProjects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProjectResponse],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    async def delete_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSourceRepositoryResponse, DeleteSourceRepositoryErrorBody]:
        """Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It
        can only be used to delete a Amazon CodeCatalyst source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSourceRepositoryResponse],
            error_mapper=delete_source_repository_error_mapper,
            request_options=request_options,
        )

    async def delete_space(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSpaceResponse, DeleteSpaceErrorBody]:
        """Deletes a space. Deleting a space cannot be undone. Additionally, since space names must be unique across
        Amazon CodeCatalyst, you cannot reuse names of deleted spaces.

        Args:
            name: The name of the space. To retrieve a list of space names, use ListSpaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSpaceResponse],
            error_mapper=delete_space_error_mapper,
            request_options=request_options,
        )

    async def get_dev_environment2(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironment2ErrorBody]:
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
            error_mapper=get_dev_environment2_error_mapper,
            request_options=request_options,
        )

    async def get_project(
        self, space_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectResponse, GetProjectErrorBody]:
        """Returns information about a project.

        Args:
            space_name: The name of the space.
            name: The name of the project in the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProjectResponse],
            error_mapper=get_project_error_mapper,
            request_options=request_options,
        )

    async def get_source_repository(
        self, space_name: str, project_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSourceRepositoryResponse, GetSourceRepositoryErrorBody]:
        """Returns information about a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSourceRepositoryResponse],
            error_mapper=get_source_repository_error_mapper,
            request_options=request_options,
        )

    async def get_source_repository_clone_urls(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSourceRepositoryCloneUrlsResponse, GetSourceRepositoryCloneUrlsErrorBody]:
        """Returns information about the URLs that can be used with a Git client to clone a source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/cloneUrls"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSourceRepositoryCloneUrlsResponse],
            error_mapper=get_source_repository_clone_urls_error_mapper,
            request_options=request_options,
        )

    async def get_space(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSpaceResponse, GetSpaceErrorBody]:
        """Returns information about an space.

        Args:
            name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSpaceResponse],
            error_mapper=get_space_error_mapper,
            request_options=request_options,
        )

    async def get_subscription(
        self, space_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionResponse, GetSubscriptionErrorBody]:
        """Returns information about the Amazon Web Services account used for billing purposes and the billing plan for
        the space.

        Args:
            space_name: The name of the space.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/spaces/{spaceName}/subscription"),
            path_params=[param[str]("spaceName", space_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionResponse],
            error_mapper=get_subscription_error_mapper,
            request_options=request_options,
        )

    async def list_dev_environment_sessions2(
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
    ) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessions2ErrorBody]:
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
            error_mapper=list_dev_environment_sessions2_error_mapper,
            request_options=request_options,
        )

    async def list_dev_environments2(
        self,
        space_name: str,
        *,
        body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironments2ErrorBody]:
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
            error_mapper=list_dev_environments2_error_mapper,
            request_options=request_options,
        )

    async def list_event_logs(
        self,
        space_name: str,
        *,
        body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventLogsResponse, ListEventLogsErrorBody]:
        """Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit
        user and system activity in a space. For more information, see Monitoring in the Amazon CodeCatalyst User Guide.
        ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of
        management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event
        history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more
        information, see Working with CloudTrail Event History and Working with CloudTrail trails.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/eventLogs"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventLogsResponse],
            error_mapper=list_event_logs_error_mapper,
            request_options=request_options,
        )

    async def list_projects(
        self,
        space_name: str,
        *,
        body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsResponse, ListProjectsErrorBody]:
        """Retrieves a list of projects.

        Args:
            space_name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects"),
            path_params=[param[str]("spaceName", space_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProjectsResponse],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    async def list_source_repositories(
        self,
        space_name: str,
        project_name: str,
        *,
        body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceRepositoriesResponse, ListSourceRepositoriesErrorBody]:
        """Retrieves a list of source repositories in a project.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories"),
            path_params=[param[str]("spaceName", space_name), param[str]("projectName", project_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSourceRepositoriesResponse],
            error_mapper=list_source_repositories_error_mapper,
            request_options=request_options,
        )

    async def list_source_repository_branches(
        self,
        space_name: str,
        project_name: str,
        source_repository_name: str,
        *,
        body: (
            V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
            | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceRepositoryBranchesResponse, ListSourceRepositoryBranchesErrorBody]:
        """Retrieves a list of branches in a specified source repository.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            source_repository_name: The name of the source repository.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("sourceRepositoryName", source_repository_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest
                    | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSourceRepositoryBranchesResponse],
            error_mapper=list_source_repository_branches_error_mapper,
            request_options=request_options,
        )

    async def list_spaces(
        self,
        *,
        body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSpacesResponse, ListSpacesErrorBody]:
        """Retrieves a list of spaces.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/spaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSpacesResponse],
            error_mapper=list_spaces_error_mapper,
            request_options=request_options,
        )

    async def start_dev_environment(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentResponse, StartDevEnvironmentErrorBody]:
        """Starts a specified Dev Environment and puts it into an active state.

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
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/start"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDevEnvironmentResponse],
            error_mapper=start_dev_environment_error_mapper,
            request_options=request_options,
        )

    async def start_dev_environment_session2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: (
            V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSession2ErrorBody]:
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
            error_mapper=start_dev_environment_session2_error_mapper,
            request_options=request_options,
        )

    async def stop_dev_environment(
        self, space_name: str, project_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopDevEnvironmentResponse, StopDevEnvironmentErrorBody]:
        """Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not
        consume compute minutes.

        Args:
            space_name: The name of the space.
            project_name: The name of the project in the space.
            id_: The system-generated unique ID of the Dev Environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/stop"
            ),
            path_params=[
                param[str]("spaceName", space_name),
                param[str]("projectName", project_name),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopDevEnvironmentResponse],
            error_mapper=stop_dev_environment_error_mapper,
            request_options=request_options,
        )

    async def stop_dev_environment_session2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSession2ErrorBody]:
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
            error_mapper=stop_dev_environment_session2_error_mapper,
            request_options=request_options,
        )

    async def update_dev_environment2(
        self,
        space_name: str,
        project_name: str,
        id_: str,
        *,
        body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironment2ErrorBody]:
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
            error_mapper=update_dev_environment2_error_mapper,
            request_options=request_options,
        )

    async def update_project(
        self,
        space_name: str,
        name: str,
        *,
        body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]:
        """Changes one or more values for a project.

        Args:
            space_name: The name of the space.
            name: The name of the project.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{spaceName}/projects/{name}"),
            path_params=[param[str]("spaceName", space_name), param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProjectResponse],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )

    async def update_space(
        self,
        name: str,
        *,
        body: V1SpacesRequest | V1SpacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSpaceResponse, UpdateSpaceErrorBody]:
        """Changes one or more values for a space.

        Args:
            name: The name of the space.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/spaces/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SpacesRequest | V1SpacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSpaceResponse],
            error_mapper=update_space_error_mapper,
            request_options=request_options,
        )
