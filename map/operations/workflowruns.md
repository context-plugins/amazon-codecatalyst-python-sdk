<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workflowruns — operations

Accessor: `client.workflowruns` · Source: `amazon_codecatalyst/apis/workflowruns.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workflowruns.get_workflow_run

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow_run(space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `id_`, `project_name`
- **Params**: `space_name` — path `spaceName` · `id_` — path `id` · `project_name` — path `projectName`
- **Returns (parsed)**: `GetWorkflowRunResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowRunResponse, GetWorkflowRunErrorBody]`
- **Error**: `GetWorkflowRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowRunResponse` | `amazon_codecatalyst/models/get_workflow_run_response.py` |
| `GetWorkflowRunErrorBody` | `amazon_codecatalyst/errors/get_workflow_run_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.workflowruns.list_workflow_runs

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns`
- **Auth**: `sigv4`
- **Signature**: `def list_workflow_runs(space_name: str, project_name: str, *, workflow_id: str | None = None, next_token: str | None = None, max_results: int | None = None, body: V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `workflow_id` — query `workflowId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListWorkflowRunsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowRunsResponse, ListWorkflowRunsErrorBody]`
- **Error**: `ListWorkflowRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns` | `amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request_list_workflow_runs.py` |
| `V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict` | `amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request_list_workflow_runs.py` |
| `ListWorkflowRunsResponse` | `amazon_codecatalyst/models/list_workflow_runs_response.py` |
| `ListWorkflowRunsErrorBody` | `amazon_codecatalyst/errors/list_workflow_runs_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.workflowruns.start_workflow_run

- **Route**: `PUT /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns`
- **Auth**: `sigv4`
- **Signature**: `def start_workflow_run(space_name: str, project_name: str, workflow_id: str, *, body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`, `workflow_id`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `workflow_id` — query `workflowId` · `body` — JSON body
- **Returns (parsed)**: `StartWorkflowRunResponse`
- **Returns (raw)**: `ApiResult[StartWorkflowRunResponse, StartWorkflowRunErrorBody]`
- **Error**: `StartWorkflowRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsWorkflowRunsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request.py` |
| `V1SpacesProjectsWorkflowRunsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request.py` |
| `StartWorkflowRunResponse` | `amazon_codecatalyst/models/start_workflow_run_response.py` |
| `StartWorkflowRunErrorBody` | `amazon_codecatalyst/errors/start_workflow_run_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

