<!-- Generated file — do not edit; regenerated with the SDK. -->

# Session — operations

Accessor: `client.session` · Source: `amazon_codecatalyst/apis/session.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.session.list_dev_environment_sessions

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{devEnvironmentId}/sessions`
- **Auth**: `sigv4`
- **Signature**: `def list_dev_environment_sessions(space_name: str, project_name: str, dev_environment_id: str, *, body: V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `dev_environment_id`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `dev_environment_id` — path `devEnvironmentId` · `body` — JSON body
- **Returns (parsed)**: `ListDevEnvironmentSessionsResponse`
- **Returns (raw)**: `ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessionsErrorBody]`
- **Error**: `ListDevEnvironmentSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py` |
| `V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py` |
| `ListDevEnvironmentSessionsResponse` | `amazon_codecatalyst/models/list_dev_environment_sessions_response.py` |
| `ListDevEnvironmentSessionsErrorBody` | `amazon_codecatalyst/errors/list_dev_environment_sessions_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.session.start_dev_environment_session

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session`
- **Auth**: `sigv4`
- **Signature**: `def start_dev_environment_session(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `StartDevEnvironmentSessionResponse`
- **Returns (raw)**: `ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSessionErrorBody]`
- **Error**: `StartDevEnvironmentSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsDevEnvironmentsIdSessionRequest` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py` |
| `V1SpacesProjectsDevEnvironmentsIdSessionRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py` |
| `StartDevEnvironmentSessionResponse` | `amazon_codecatalyst/models/start_dev_environment_session_response.py` |
| `StartDevEnvironmentSessionErrorBody` | `amazon_codecatalyst/errors/start_dev_environment_session_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.session.stop_dev_environment_session

- **Route**: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session/{sessionId}`
- **Auth**: `sigv4`
- **Signature**: `def stop_dev_environment_session(space_name: str, project_name: str, id_: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `id_`, `session_id`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `id_` — path `id` · `session_id` — path `sessionId`
- **Returns (parsed)**: `StopDevEnvironmentSessionResponse`
- **Returns (raw)**: `ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSessionErrorBody]`
- **Error**: `StopDevEnvironmentSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopDevEnvironmentSessionResponse` | `amazon_codecatalyst/models/stop_dev_environment_session_response.py` |
| `StopDevEnvironmentSessionErrorBody` | `amazon_codecatalyst/errors/stop_dev_environment_session_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.session.verify_session

- **Route**: `GET /session`
- **Auth**: `sigv4`
- **Signature**: `def verify_session(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `VerifySessionResponse`
- **Returns (raw)**: `ApiResult[VerifySessionResponse, VerifySessionErrorBody]`
- **Error**: `VerifySessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VerifySessionResponse` | `amazon_codecatalyst/models/verify_session_response.py` |
| `VerifySessionErrorBody` | `amazon_codecatalyst/errors/verify_session_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

