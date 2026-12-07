<!-- Generated file — do not edit; regenerated with the SDK. -->

# Spaces — operations

Accessor: `client.spaces` · Source: `amazon_codecatalyst/apis/spaces.py` · 28 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.spaces.create_dev_environment2

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def create_dev_environment2(space_name: str, project_name: str, *, body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `body` — JSON body
- **Returns (parsed)**: `CreateDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironment2ErrorBody]`
- **Error**: `CreateDevEnvironment2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py` |
| `V1SpacesProjectsDevEnvironmentsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py` |
| `CreateDevEnvironmentResponse` | `amazon_codecatalyst/models/create_dev_environment_response.py` |
| `CreateDevEnvironment2ErrorBody` | `amazon_codecatalyst/errors/create_dev_environment2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.create_project

- **Route**: `PUT /v1/spaces/{spaceName}/projects`
- **Auth**: `sigv4`
- **Signature**: `def create_project(space_name: str, *, body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName` · `body` — JSON body
- **Returns (parsed)**: `CreateProjectResponse`
- **Returns (raw)**: `ApiResult[CreateProjectResponse, CreateProjectErrorBody]`
- **Error**: `CreateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_request.py` |
| `V1SpacesProjectsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_request.py` |
| `CreateProjectResponse` | `amazon_codecatalyst/models/create_project_response.py` |
| `CreateProjectErrorBody` | `amazon_codecatalyst/errors/create_project_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.create_source_repository

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}`
- **Auth**: `sigv4`
- **Signature**: `def create_source_repository(space_name: str, project_name: str, name: str, *, body: V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `name` — path · `body` — JSON body
- **Returns (parsed)**: `CreateSourceRepositoryResponse`
- **Returns (raw)**: `ApiResult[CreateSourceRepositoryResponse, CreateSourceRepositoryErrorBody]`
- **Error**: `CreateSourceRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsSourceRepositoriesNameRequest` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_name_request.py` |
| `V1SpacesProjectsSourceRepositoriesNameRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_name_request.py` |
| `CreateSourceRepositoryResponse` | `amazon_codecatalyst/models/create_source_repository_response.py` |
| `CreateSourceRepositoryErrorBody` | `amazon_codecatalyst/errors/create_source_repository_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.create_source_repository_branch

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches/{name}`
- **Auth**: `sigv4`
- **Signature**: `def create_source_repository_branch(space_name: str, project_name: str, source_repository_name: str, name: str, *, body: V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `source_repository_name`, `name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `source_repository_name` — path `sourceRepositoryName` · `name` — path · `body` — JSON body
- **Returns (parsed)**: `CreateSourceRepositoryBranchResponse`
- **Returns (raw)**: `ApiResult[CreateSourceRepositoryBranchResponse, CreateSourceRepositoryBranchErrorBody]`
- **Error**: `CreateSourceRepositoryBranchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_name_request.py` |
| `V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_name_request.py` |
| `CreateSourceRepositoryBranchResponse` | `amazon_codecatalyst/models/create_source_repository_branch_response.py` |
| `CreateSourceRepositoryBranchErrorBody` | `amazon_codecatalyst/errors/create_source_repository_branch_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.delete_dev_environment2

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_dev_environment2(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id`
- **Returns (parsed)**: `DeleteDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironment2ErrorBody]`
- **Error**: `DeleteDevEnvironment2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDevEnvironmentResponse` | `amazon_codecatalyst/models/delete_dev_environment_response.py` |
| `DeleteDevEnvironment2ErrorBody` | `amazon_codecatalyst/errors/delete_dev_environment2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.delete_project

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_project(space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `name`
- **Params**: `space_name` — path `spaceName` · `name` — path
- **Returns (parsed)**: `DeleteProjectResponse`
- **Returns (raw)**: `ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]`
- **Error**: `DeleteProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProjectResponse` | `amazon_codecatalyst/models/delete_project_response.py` |
| `DeleteProjectErrorBody` | `amazon_codecatalyst/errors/delete_project_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.delete_source_repository

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_source_repository(space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `name` — path
- **Returns (parsed)**: `DeleteSourceRepositoryResponse`
- **Returns (raw)**: `ApiResult[DeleteSourceRepositoryResponse, DeleteSourceRepositoryErrorBody]`
- **Error**: `DeleteSourceRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSourceRepositoryResponse` | `amazon_codecatalyst/models/delete_source_repository_response.py` |
| `DeleteSourceRepositoryErrorBody` | `amazon_codecatalyst/errors/delete_source_repository_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.delete_space

- **Route**: `DELETE /v1/spaces/{name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_space(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `DeleteSpaceResponse`
- **Returns (raw)**: `ApiResult[DeleteSpaceResponse, DeleteSpaceErrorBody]`
- **Error**: `DeleteSpaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSpaceResponse` | `amazon_codecatalyst/models/delete_space_response.py` |
| `DeleteSpaceErrorBody` | `amazon_codecatalyst/errors/delete_space_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_dev_environment2

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_dev_environment2(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id`
- **Returns (parsed)**: `GetDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[GetDevEnvironmentResponse, GetDevEnvironment2ErrorBody]`
- **Error**: `GetDevEnvironment2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDevEnvironmentResponse` | `amazon_codecatalyst/models/get_dev_environment_response.py` |
| `GetDevEnvironment2ErrorBody` | `amazon_codecatalyst/errors/get_dev_environment2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_project

- **Route**: `GET /v1/spaces/{spaceName}/projects/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_project(space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `name`
- **Params**: `space_name` — path `spaceName` · `name` — path
- **Returns (parsed)**: `GetProjectResponse`
- **Returns (raw)**: `ApiResult[GetProjectResponse, GetProjectErrorBody]`
- **Error**: `GetProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProjectResponse` | `amazon_codecatalyst/models/get_project_response.py` |
| `GetProjectErrorBody` | `amazon_codecatalyst/errors/get_project_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_source_repository

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_source_repository(space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `name` — path
- **Returns (parsed)**: `GetSourceRepositoryResponse`
- **Returns (raw)**: `ApiResult[GetSourceRepositoryResponse, GetSourceRepositoryErrorBody]`
- **Error**: `GetSourceRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSourceRepositoryResponse` | `amazon_codecatalyst/models/get_source_repository_response.py` |
| `GetSourceRepositoryErrorBody` | `amazon_codecatalyst/errors/get_source_repository_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_source_repository_clone_urls

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/cloneUrls`
- **Auth**: `sigv4`
- **Signature**: `def get_source_repository_clone_urls(space_name: str, project_name: str, source_repository_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `source_repository_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `source_repository_name` — path `sourceRepositoryName`
- **Returns (parsed)**: `GetSourceRepositoryCloneUrlsResponse`
- **Returns (raw)**: `ApiResult[GetSourceRepositoryCloneUrlsResponse, GetSourceRepositoryCloneUrlsErrorBody]`
- **Error**: `GetSourceRepositoryCloneUrlsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSourceRepositoryCloneUrlsResponse` | `amazon_codecatalyst/models/get_source_repository_clone_urls_response.py` |
| `GetSourceRepositoryCloneUrlsErrorBody` | `amazon_codecatalyst/errors/get_source_repository_clone_urls_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_space

- **Route**: `GET /v1/spaces/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_space(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `GetSpaceResponse`
- **Returns (raw)**: `ApiResult[GetSpaceResponse, GetSpaceErrorBody]`
- **Error**: `GetSpaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSpaceResponse` | `amazon_codecatalyst/models/get_space_response.py` |
| `GetSpaceErrorBody` | `amazon_codecatalyst/errors/get_space_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.get_subscription

- **Route**: `GET /v1/spaces/{spaceName}/subscription`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription(space_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName`
- **Returns (parsed)**: `GetSubscriptionResponse`
- **Returns (raw)**: `ApiResult[GetSubscriptionResponse, GetSubscriptionErrorBody]`
- **Error**: `GetSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionResponse` | `amazon_codecatalyst/models/get_subscription_response.py` |
| `GetSubscriptionErrorBody` | `amazon_codecatalyst/errors/get_subscription_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_dev_environment_sessions2

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{devEnvironmentId}/sessions`
- **Auth**: `sigv4`
- **Signature**: `def list_dev_environment_sessions2(space_name: str, project_name: str, dev_environment_id: str, *, body: V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `dev_environment_id`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `dev_environment_id` — path `devEnvironmentId` · `body` — JSON body
- **Returns (parsed)**: `ListDevEnvironmentSessionsResponse`
- **Returns (raw)**: `ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessions2ErrorBody]`
- **Error**: `ListDevEnvironmentSessions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py` |
| `V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py` |
| `ListDevEnvironmentSessionsResponse` | `amazon_codecatalyst/models/list_dev_environment_sessions_response.py` |
| `ListDevEnvironmentSessions2ErrorBody` | `amazon_codecatalyst/errors/list_dev_environment_sessions2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_dev_environments2

- **Route**: `POST /v1/spaces/{spaceName}/devEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def list_dev_environments2(space_name: str, *, body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName` · `body` — JSON body
- **Returns (parsed)**: `ListDevEnvironmentsResponse`
- **Returns (raw)**: `ApiResult[ListDevEnvironmentsResponse, ListDevEnvironments2ErrorBody]`
- **Error**: `ListDevEnvironments2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesDevEnvironmentsRequest` | `amazon_codecatalyst/models/v1_spaces_dev_environments_request.py` |
| `V1SpacesDevEnvironmentsRequestDict` | `amazon_codecatalyst/models/v1_spaces_dev_environments_request.py` |
| `ListDevEnvironmentsResponse` | `amazon_codecatalyst/models/list_dev_environments_response.py` |
| `ListDevEnvironments2ErrorBody` | `amazon_codecatalyst/errors/list_dev_environments2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_event_logs

- **Route**: `POST /v1/spaces/{spaceName}/eventLogs`
- **Auth**: `sigv4`
- **Signature**: `def list_event_logs(space_name: str, *, body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName` · `body` — JSON body
- **Returns (parsed)**: `ListEventLogsResponse`
- **Returns (raw)**: `ApiResult[ListEventLogsResponse, ListEventLogsErrorBody]`
- **Error**: `ListEventLogsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesEventLogsRequest` | `amazon_codecatalyst/models/v1_spaces_event_logs_request.py` |
| `V1SpacesEventLogsRequestDict` | `amazon_codecatalyst/models/v1_spaces_event_logs_request.py` |
| `ListEventLogsResponse` | `amazon_codecatalyst/models/list_event_logs_response.py` |
| `ListEventLogsErrorBody` | `amazon_codecatalyst/errors/list_event_logs_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_projects

- **Route**: `POST /v1/spaces/{spaceName}/projects`
- **Auth**: `sigv4`
- **Signature**: `def list_projects(space_name: str, *, body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName` · `body` — JSON body
- **Returns (parsed)**: `ListProjectsResponse`
- **Returns (raw)**: `ApiResult[ListProjectsResponse, ListProjectsErrorBody]`
- **Error**: `ListProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsRequestListProjects` | `amazon_codecatalyst/models/v1_spaces_projects_request_list_projects.py` |
| `V1SpacesProjectsRequestListProjectsDict` | `amazon_codecatalyst/models/v1_spaces_projects_request_list_projects.py` |
| `ListProjectsResponse` | `amazon_codecatalyst/models/list_projects_response.py` |
| `ListProjectsErrorBody` | `amazon_codecatalyst/errors/list_projects_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_source_repositories

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories`
- **Auth**: `sigv4`
- **Signature**: `def list_source_repositories(space_name: str, project_name: str, *, body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `body` — JSON body
- **Returns (parsed)**: `ListSourceRepositoriesResponse`
- **Returns (raw)**: `ApiResult[ListSourceRepositoriesResponse, ListSourceRepositoriesErrorBody]`
- **Error**: `ListSourceRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsSourceRepositoriesRequest` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_request.py` |
| `V1SpacesProjectsSourceRepositoriesRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_request.py` |
| `ListSourceRepositoriesResponse` | `amazon_codecatalyst/models/list_source_repositories_response.py` |
| `ListSourceRepositoriesErrorBody` | `amazon_codecatalyst/errors/list_source_repositories_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_source_repository_branches

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches`
- **Auth**: `sigv4`
- **Signature**: `def list_source_repository_branches(space_name: str, project_name: str, source_repository_name: str, *, body: V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `source_repository_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `source_repository_name` — path `sourceRepositoryName` · `body` — JSON body
- **Returns (parsed)**: `ListSourceRepositoryBranchesResponse`
- **Returns (raw)**: `ApiResult[ListSourceRepositoryBranchesResponse, ListSourceRepositoryBranchesErrorBody]`
- **Error**: `ListSourceRepositoryBranchesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_request.py` |
| `V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_request.py` |
| `ListSourceRepositoryBranchesResponse` | `amazon_codecatalyst/models/list_source_repository_branches_response.py` |
| `ListSourceRepositoryBranchesErrorBody` | `amazon_codecatalyst/errors/list_source_repository_branches_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.list_spaces

- **Route**: `POST /v1/spaces`
- **Auth**: `sigv4`
- **Signature**: `def list_spaces(*, body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListSpacesResponse`
- **Returns (raw)**: `ApiResult[ListSpacesResponse, ListSpacesErrorBody]`
- **Error**: `ListSpacesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesRequestListSpaces` | `amazon_codecatalyst/models/v1_spaces_request_list_spaces.py` |
| `V1SpacesRequestListSpacesDict` | `amazon_codecatalyst/models/v1_spaces_request_list_spaces.py` |
| `ListSpacesResponse` | `amazon_codecatalyst/models/list_spaces_response.py` |
| `ListSpacesErrorBody` | `amazon_codecatalyst/errors/list_spaces_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.start_dev_environment

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/start`
- **Auth**: `sigv4`
- **Signature**: `def start_dev_environment(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `StartDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[StartDevEnvironmentResponse, StartDevEnvironmentErrorBody]`
- **Error**: `StartDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsIdStartRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_start_request.py` |
| `V1SpacesProjectsDevEnvironmentsIdStartRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_start_request.py` |
| `StartDevEnvironmentResponse` | `amazon_codecatalyst/models/start_dev_environment_response.py` |
| `StartDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/start_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.start_dev_environment_session2

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session`
- **Auth**: `sigv4`
- **Signature**: `def start_dev_environment_session2(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `StartDevEnvironmentSessionResponse`
- **Returns (raw)**: `ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSession2ErrorBody]`
- **Error**: `StartDevEnvironmentSession2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsIdSessionRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py` |
| `V1SpacesProjectsDevEnvironmentsIdSessionRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py` |
| `StartDevEnvironmentSessionResponse` | `amazon_codecatalyst/models/start_dev_environment_session_response.py` |
| `StartDevEnvironmentSession2ErrorBody` | `amazon_codecatalyst/errors/start_dev_environment_session2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.stop_dev_environment

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id`
- **Returns (parsed)**: `StopDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[StopDevEnvironmentResponse, StopDevEnvironmentErrorBody]`
- **Error**: `StopDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopDevEnvironmentResponse` | `amazon_codecatalyst/models/stop_dev_environment_response.py` |
| `StopDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/stop_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.stop_dev_environment_session2

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session/{sessionId}`
- **Auth**: `sigv4`
- **Signature**: `def stop_dev_environment_session2(space_name: str, project_name: str, id_: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`, `session_id`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `session_id` — path `sessionId`
- **Returns (parsed)**: `StopDevEnvironmentSessionResponse`
- **Returns (raw)**: `ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSession2ErrorBody]`
- **Error**: `StopDevEnvironmentSession2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopDevEnvironmentSessionResponse` | `amazon_codecatalyst/models/stop_dev_environment_session_response.py` |
| `StopDevEnvironmentSession2ErrorBody` | `amazon_codecatalyst/errors/stop_dev_environment_session2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.update_dev_environment2

- **Route**: `PATCH /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_dev_environment2(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironment2ErrorBody]`
- **Error**: `UpdateDevEnvironment2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsIdRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py` |
| `V1SpacesProjectsDevEnvironmentsIdRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py` |
| `UpdateDevEnvironmentResponse` | `amazon_codecatalyst/models/update_dev_environment_response.py` |
| `UpdateDevEnvironment2ErrorBody` | `amazon_codecatalyst/errors/update_dev_environment2_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.update_project

- **Route**: `PATCH /v1/spaces/{spaceName}/projects/{name}`
- **Auth**: `sigv4`
- **Signature**: `def update_project(space_name: str, name: str, *, body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `name`
- **Params**: `space_name` — path `spaceName` · `name` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateProjectResponse`
- **Returns (raw)**: `ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]`
- **Error**: `UpdateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsRequestUpdateProject` | `amazon_codecatalyst/models/v1_spaces_projects_request_update_project.py` |
| `V1SpacesProjectsRequestUpdateProjectDict` | `amazon_codecatalyst/models/v1_spaces_projects_request_update_project.py` |
| `UpdateProjectResponse` | `amazon_codecatalyst/models/update_project_response.py` |
| `UpdateProjectErrorBody` | `amazon_codecatalyst/errors/update_project_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.spaces.update_space

- **Route**: `PATCH /v1/spaces/{name}`
- **Auth**: `sigv4`
- **Signature**: `def update_space(name: str, *, body: V1SpacesRequest | V1SpacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateSpaceResponse`
- **Returns (raw)**: `ApiResult[UpdateSpaceResponse, UpdateSpaceErrorBody]`
- **Error**: `UpdateSpaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesRequest` | `amazon_codecatalyst/models/v1_spaces_request.py` |
| `V1SpacesRequestDict` | `amazon_codecatalyst/models/v1_spaces_request.py` |
| `UpdateSpaceResponse` | `amazon_codecatalyst/models/update_space_response.py` |
| `UpdateSpaceErrorBody` | `amazon_codecatalyst/errors/update_space_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

