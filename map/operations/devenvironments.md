<!-- Generated file — do not edit; regenerated with the SDK. -->

# Devenvironments — operations

Accessor: `client.devenvironments` · Source: `amazon_codecatalyst/apis/devenvironments.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.devenvironments.create_dev_environment

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def create_dev_environment(space_name: str, project_name: str, *, body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `body` — JSON body
- **Returns (parsed)**: `CreateDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironmentErrorBody]`
- **Error**: `CreateDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py` |
| `V1SpacesProjectsDevEnvironmentsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py` |
| `CreateDevEnvironmentResponse` | `amazon_codecatalyst/models/create_dev_environment_response.py` |
| `CreateDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/create_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.devenvironments.delete_dev_environment

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id`
- **Returns (parsed)**: `DeleteDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironmentErrorBody]`
- **Error**: `DeleteDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDevEnvironmentResponse` | `amazon_codecatalyst/models/delete_dev_environment_response.py` |
| `DeleteDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/delete_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.devenvironments.get_dev_environment

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id`
- **Returns (parsed)**: `GetDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[GetDevEnvironmentResponse, GetDevEnvironmentErrorBody]`
- **Error**: `GetDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDevEnvironmentResponse` | `amazon_codecatalyst/models/get_dev_environment_response.py` |
| `GetDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/get_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.devenvironments.list_dev_environments

- **Route**: `POST /v1/spaces/{spaceName}/devEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def list_dev_environments(space_name: str, *, body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`
- **Params**: `space_name` — path `spaceName` · `body` — JSON body
- **Returns (parsed)**: `ListDevEnvironmentsResponse`
- **Returns (raw)**: `ApiResult[ListDevEnvironmentsResponse, ListDevEnvironmentsErrorBody]`
- **Error**: `ListDevEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesDevEnvironmentsRequest` | `amazon_codecatalyst/models/v1_spaces_dev_environments_request.py` |
| `V1SpacesDevEnvironmentsRequestDict` | `amazon_codecatalyst/models/v1_spaces_dev_environments_request.py` |
| `ListDevEnvironmentsResponse` | `amazon_codecatalyst/models/list_dev_environments_response.py` |
| `ListDevEnvironmentsErrorBody` | `amazon_codecatalyst/errors/list_dev_environments_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.devenvironments.update_dev_environment

- **Route**: `PATCH /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_dev_environment(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateDevEnvironmentResponse`
- **Returns (raw)**: `ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironmentErrorBody]`
- **Error**: `UpdateDevEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsIdRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py` |
| `V1SpacesProjectsDevEnvironmentsIdRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py` |
| `UpdateDevEnvironmentResponse` | `amazon_codecatalyst/models/update_dev_environment_response.py` |
| `UpdateDevEnvironmentErrorBody` | `amazon_codecatalyst/errors/update_dev_environment_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

