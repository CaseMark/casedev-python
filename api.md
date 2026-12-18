# Connectors

## V1

Types:

```python
from casedev.types.connectors import (
    SyncLinkLinkRun,
    SyncLinkRun,
    TransferLinkRun,
    TransferRun,
    V1SyncLinkResponse,
    V1TransferResponse,
)
```

Methods:

- <code title="post /connectors/v1/fetch">client.connectors.v1.<a href="./src/casedev/resources/connectors/v1/v1.py">fetch</a>(\*\*<a href="src/casedev/types/connectors/v1_fetch_params.py">params</a>) -> None</code>
- <code title="post /connectors/v1/sync-link">client.connectors.v1.<a href="./src/casedev/resources/connectors/v1/v1.py">sync_link</a>(\*\*<a href="src/casedev/types/connectors/v1_sync_link_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1_sync_link_response.py">V1SyncLinkResponse</a></code>
- <code title="post /connectors/v1/transfer">client.connectors.v1.<a href="./src/casedev/resources/connectors/v1/v1.py">transfer</a>(\*\*<a href="src/casedev/types/connectors/v1_transfer_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1_transfer_response.py">V1TransferResponse</a></code>

### Applications

#### Keys

Types:

```python
from casedev.types.connectors.v1.applications import KeyBindResponse
```

Methods:

- <code title="put /connectors/v1/applications/{id}/keys/{keyId}">client.connectors.v1.applications.keys.<a href="./src/casedev/resources/connectors/v1/applications/keys.py">bind</a>(key_id, \*, id) -> <a href="./src/casedev/types/connectors/v1/applications/key_bind_response.py">KeyBindResponse</a></code>
- <code title="delete /connectors/v1/applications/{id}/keys/{keyId}">client.connectors.v1.applications.keys.<a href="./src/casedev/resources/connectors/v1/applications/keys.py">revoke</a>(key_id, \*, id) -> None</code>

### Installations

Types:

```python
from casedev.types.connectors.v1 import InstallationListResponse
```

Methods:

- <code title="get /connectors/v1/installations">client.connectors.v1.installations.<a href="./src/casedev/resources/connectors/v1/installations/installations.py">list</a>(\*\*<a href="src/casedev/types/connectors/v1/installation_list_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/installation_list_response.py">InstallationListResponse</a></code>
- <code title="post /connectors/v1/installations">client.connectors.v1.installations.<a href="./src/casedev/resources/connectors/v1/installations/installations.py">ensure</a>(\*\*<a href="src/casedev/types/connectors/v1/installation_ensure_params.py">params</a>) -> None</code>

#### Tokens

Types:

```python
from casedev.types.connectors.v1.installations import TokenCreateResponse
```

Methods:

- <code title="post /connectors/v1/installations/{id}/tokens">client.connectors.v1.installations.tokens.<a href="./src/casedev/resources/connectors/v1/installations/tokens.py">create</a>(id, \*\*<a href="src/casedev/types/connectors/v1/installations/token_create_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/installations/token_create_response.py">TokenCreateResponse</a></code>
- <code title="delete /connectors/v1/installations/{id}/tokens/{tokenId}">client.connectors.v1.installations.tokens.<a href="./src/casedev/resources/connectors/v1/installations/tokens.py">revoke</a>(token_id, \*, id) -> None</code>

#### Vaults

Methods:

- <code title="get /connectors/v1/installations/{id}/vaults">client.connectors.v1.installations.vaults.<a href="./src/casedev/resources/connectors/v1/installations/vaults.py">list</a>(id) -> None</code>
- <code title="put /connectors/v1/installations/{id}/vaults/{vaultId}">client.connectors.v1.installations.vaults.<a href="./src/casedev/resources/connectors/v1/installations/vaults.py">grant</a>(vault_id, \*, id, \*\*<a href="src/casedev/types/connectors/v1/installations/vault_grant_params.py">params</a>) -> None</code>
- <code title="delete /connectors/v1/installations/{id}/vaults/{vaultId}">client.connectors.v1.installations.vaults.<a href="./src/casedev/resources/connectors/v1/installations/vaults.py">revoke</a>(vault_id, \*, id) -> None</code>

### Connections

Types:

```python
from casedev.types.connectors.v1 import (
    ConnectionCreateResponse,
    ConnectionRetrieveResponse,
    ConnectionListResponse,
    ConnectionBrowseResponse,
    ConnectionCreateMicrosoftAdminApprovalResponse,
    ConnectionListContentsResponse,
    ConnectionResolveLinkResponse,
    ConnectionSearchResponse,
)
```

Methods:

- <code title="post /connectors/v1/connections">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">create</a>(\*\*<a href="src/casedev/types/connectors/v1/connection_create_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_create_response.py">ConnectionCreateResponse</a></code>
- <code title="get /connectors/v1/connections/{id}">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">retrieve</a>(id) -> <a href="./src/casedev/types/connectors/v1/connection_retrieve_response.py">ConnectionRetrieveResponse</a></code>
- <code title="get /connectors/v1/connections">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">list</a>(\*\*<a href="src/casedev/types/connectors/v1/connection_list_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_list_response.py">ConnectionListResponse</a></code>
- <code title="delete /connectors/v1/connections/{id}">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">delete</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_delete_params.py">params</a>) -> None</code>
- <code title="get /connectors/v1/connections/{id}/browse">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">browse</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_browse_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_browse_response.py">ConnectionBrowseResponse</a></code>
- <code title="post /connectors/v1/connections/{id}/folders">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">create_folder</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_create_folder_params.py">params</a>) -> None</code>
- <code title="post /connectors/v1/connections/{id}/microsoft-admin-approval">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">create_microsoft_admin_approval</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_create_microsoft_admin_approval_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_create_microsoft_admin_approval_response.py">ConnectionCreateMicrosoftAdminApprovalResponse</a></code>
- <code title="get /connectors/v1/connections/{id}/contents">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">list_contents</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_list_contents_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_list_contents_response.py">ConnectionListContentsResponse</a></code>
- <code title="get /connectors/v1/connections/{id}/resolve">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">resolve_link</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_resolve_link_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_resolve_link_response.py">ConnectionResolveLinkResponse</a></code>
- <code title="get /connectors/v1/connections/{id}/search">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">search</a>(id, \*\*<a href="src/casedev/types/connectors/v1/connection_search_params.py">params</a>) -> <a href="./src/casedev/types/connectors/v1/connection_search_response.py">ConnectionSearchResponse</a></code>
- <code title="patch /connectors/v1/connections">client.connectors.v1.connections.<a href="./src/casedev/resources/connectors/v1/connections.py">update_all</a>(\*\*<a href="src/casedev/types/connectors/v1/connection_update_all_params.py">params</a>) -> None</code>

### Links

Methods:

- <code title="get /connectors/v1/links/{id}">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">retrieve</a>(id) -> None</code>
- <code title="patch /connectors/v1/links/{id}">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">update</a>(id, \*\*<a href="src/casedev/types/connectors/v1/link_update_params.py">params</a>) -> None</code>
- <code title="get /connectors/v1/links">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">list</a>(\*\*<a href="src/casedev/types/connectors/v1/link_list_params.py">params</a>) -> None</code>
- <code title="delete /connectors/v1/links/{id}">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">delete</a>(id, \*\*<a href="src/casedev/types/connectors/v1/link_delete_params.py">params</a>) -> None</code>
- <code title="get /connectors/v1/links/{id}/objects">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">list_objects</a>(id, \*\*<a href="src/casedev/types/connectors/v1/link_list_objects_params.py">params</a>) -> None</code>
- <code title="get /connectors/v1/links/{id}/selection">client.connectors.v1.links.<a href="./src/casedev/resources/connectors/v1/links.py">retrieve_selection_root</a>(id) -> None</code>

# System

Types:

```python
from casedev.types import SystemListServicesResponse
```

Methods:

- <code title="get /services">client.system.<a href="./src/casedev/resources/system.py">list_services</a>() -> <a href="./src/casedev/types/system_list_services_response.py">SystemListServicesResponse</a></code>

# Compute

## V1

Types:

```python
from casedev.types.compute import V1GetUsageResponse
```

Methods:

- <code title="get /compute/v1/pricing">client.compute.v1.<a href="./src/casedev/resources/compute/v1/v1.py">get_pricing</a>() -> None</code>
- <code title="get /compute/v1/usage">client.compute.v1.<a href="./src/casedev/resources/compute/v1/v1.py">get_usage</a>(\*\*<a href="src/casedev/types/compute/v1_get_usage_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1_get_usage_response.py">V1GetUsageResponse</a></code>

### Environments

Types:

```python
from casedev.types.compute.v1 import (
    EnvironmentCreateResponse,
    EnvironmentRetrieveResponse,
    EnvironmentListResponse,
    EnvironmentDeleteResponse,
    EnvironmentSetDefaultResponse,
)
```

Methods:

- <code title="post /compute/v1/environments">client.compute.v1.environments.<a href="./src/casedev/resources/compute/v1/environments.py">create</a>(\*\*<a href="src/casedev/types/compute/v1/environment_create_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/environment_create_response.py">EnvironmentCreateResponse</a></code>
- <code title="get /compute/v1/environments/{name}">client.compute.v1.environments.<a href="./src/casedev/resources/compute/v1/environments.py">retrieve</a>(name) -> <a href="./src/casedev/types/compute/v1/environment_retrieve_response.py">EnvironmentRetrieveResponse</a></code>
- <code title="get /compute/v1/environments">client.compute.v1.environments.<a href="./src/casedev/resources/compute/v1/environments.py">list</a>() -> <a href="./src/casedev/types/compute/v1/environment_list_response.py">EnvironmentListResponse</a></code>
- <code title="delete /compute/v1/environments/{name}">client.compute.v1.environments.<a href="./src/casedev/resources/compute/v1/environments.py">delete</a>(name) -> <a href="./src/casedev/types/compute/v1/environment_delete_response.py">EnvironmentDeleteResponse</a></code>
- <code title="post /compute/v1/environments/{name}/default">client.compute.v1.environments.<a href="./src/casedev/resources/compute/v1/environments.py">set_default</a>(name) -> <a href="./src/casedev/types/compute/v1/environment_set_default_response.py">EnvironmentSetDefaultResponse</a></code>

### InstanceTypes

Types:

```python
from casedev.types.compute.v1 import InstanceTypeListResponse
```

Methods:

- <code title="get /compute/v1/instance-types">client.compute.v1.instance_types.<a href="./src/casedev/resources/compute/v1/instance_types.py">list</a>() -> <a href="./src/casedev/types/compute/v1/instance_type_list_response.py">InstanceTypeListResponse</a></code>

### Instances

Types:

```python
from casedev.types.compute.v1 import (
    InstanceCreateResponse,
    InstanceRetrieveResponse,
    InstanceListResponse,
    InstanceDeleteResponse,
)
```

Methods:

- <code title="post /compute/v1/instances">client.compute.v1.instances.<a href="./src/casedev/resources/compute/v1/instances.py">create</a>(\*\*<a href="src/casedev/types/compute/v1/instance_create_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/instance_create_response.py">InstanceCreateResponse</a></code>
- <code title="get /compute/v1/instances/{id}">client.compute.v1.instances.<a href="./src/casedev/resources/compute/v1/instances.py">retrieve</a>(id) -> <a href="./src/casedev/types/compute/v1/instance_retrieve_response.py">InstanceRetrieveResponse</a></code>
- <code title="get /compute/v1/instances">client.compute.v1.instances.<a href="./src/casedev/resources/compute/v1/instances.py">list</a>() -> <a href="./src/casedev/types/compute/v1/instance_list_response.py">InstanceListResponse</a></code>
- <code title="delete /compute/v1/instances/{id}">client.compute.v1.instances.<a href="./src/casedev/resources/compute/v1/instances.py">delete</a>(id) -> <a href="./src/casedev/types/compute/v1/instance_delete_response.py">InstanceDeleteResponse</a></code>

### Secrets

Types:

```python
from casedev.types.compute.v1 import (
    SecretCreateResponse,
    SecretListResponse,
    SecretDeleteGroupResponse,
    SecretRetrieveGroupResponse,
    SecretUpdateGroupResponse,
)
```

Methods:

- <code title="post /compute/v1/secrets">client.compute.v1.secrets.<a href="./src/casedev/resources/compute/v1/secrets.py">create</a>(\*\*<a href="src/casedev/types/compute/v1/secret_create_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/secret_create_response.py">SecretCreateResponse</a></code>
- <code title="get /compute/v1/secrets">client.compute.v1.secrets.<a href="./src/casedev/resources/compute/v1/secrets.py">list</a>(\*\*<a href="src/casedev/types/compute/v1/secret_list_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/secret_list_response.py">SecretListResponse</a></code>
- <code title="delete /compute/v1/secrets/{group}">client.compute.v1.secrets.<a href="./src/casedev/resources/compute/v1/secrets.py">delete_group</a>(group, \*\*<a href="src/casedev/types/compute/v1/secret_delete_group_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/secret_delete_group_response.py">SecretDeleteGroupResponse</a></code>
- <code title="get /compute/v1/secrets/{group}">client.compute.v1.secrets.<a href="./src/casedev/resources/compute/v1/secrets.py">retrieve_group</a>(group, \*\*<a href="src/casedev/types/compute/v1/secret_retrieve_group_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/secret_retrieve_group_response.py">SecretRetrieveGroupResponse</a></code>
- <code title="put /compute/v1/secrets/{group}">client.compute.v1.secrets.<a href="./src/casedev/resources/compute/v1/secrets.py">update_group</a>(group, \*\*<a href="src/casedev/types/compute/v1/secret_update_group_params.py">params</a>) -> <a href="./src/casedev/types/compute/v1/secret_update_group_response.py">SecretUpdateGroupResponse</a></code>

# Legal

## V1

Types:

```python
from casedev.types.legal import (
    DocketDetail,
    DocketSearchResult,
    V1DocketResponse,
    V1FindResponse,
    V1GetCitationsResponse,
    V1GetCitationsFromURLResponse,
    V1GetFullTextResponse,
    V1ListCourtsResponse,
    V1ListJurisdictionsResponse,
    V1PatentSearchResponse,
    V1ResearchResponse,
    V1SecFilingResponse,
    V1SecXbrlResponse,
    V1SimilarResponse,
    V1TrademarkSearchResponse,
    V1VerifyResponse,
)
```

Methods:

- <code title="post /legal/v1/docket">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">docket</a>(\*\*<a href="src/casedev/types/legal/v1_docket_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_docket_response.py">V1DocketResponse</a></code>
- <code title="post /legal/v1/find">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">find</a>(\*\*<a href="src/casedev/types/legal/v1_find_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_find_response.py">V1FindResponse</a></code>
- <code title="post /legal/v1/citations">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">get_citations</a>(\*\*<a href="src/casedev/types/legal/v1_get_citations_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_get_citations_response.py">V1GetCitationsResponse</a></code>
- <code title="post /legal/v1/citations-from-url">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">get_citations_from_url</a>(\*\*<a href="src/casedev/types/legal/v1_get_citations_from_url_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_get_citations_from_url_response.py">V1GetCitationsFromURLResponse</a></code>
- <code title="post /legal/v1/full-text">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">get_full_text</a>(\*\*<a href="src/casedev/types/legal/v1_get_full_text_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_get_full_text_response.py">V1GetFullTextResponse</a></code>
- <code title="post /legal/v1/courts">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">list_courts</a>(\*\*<a href="src/casedev/types/legal/v1_list_courts_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_list_courts_response.py">V1ListCourtsResponse</a></code>
- <code title="post /legal/v1/jurisdictions">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">list_jurisdictions</a>(\*\*<a href="src/casedev/types/legal/v1_list_jurisdictions_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_list_jurisdictions_response.py">V1ListJurisdictionsResponse</a></code>
- <code title="post /legal/v1/patent-search">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">patent_search</a>(\*\*<a href="src/casedev/types/legal/v1_patent_search_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_patent_search_response.py">V1PatentSearchResponse</a></code>
- <code title="post /legal/v1/research">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">research</a>(\*\*<a href="src/casedev/types/legal/v1_research_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_research_response.py">V1ResearchResponse</a></code>
- <code title="post /legal/v1/sec-filing">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">sec_filing</a>(\*\*<a href="src/casedev/types/legal/v1_sec_filing_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_sec_filing_response.py">V1SecFilingResponse</a></code>
- <code title="post /legal/v1/sec-xbrl">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">sec_xbrl</a>(\*\*<a href="src/casedev/types/legal/v1_sec_xbrl_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_sec_xbrl_response.py">V1SecXbrlResponse</a></code>
- <code title="post /legal/v1/similar">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">similar</a>(\*\*<a href="src/casedev/types/legal/v1_similar_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_similar_response.py">V1SimilarResponse</a></code>
- <code title="post /legal/v1/trademark-search">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">trademark_search</a>(\*\*<a href="src/casedev/types/legal/v1_trademark_search_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_trademark_search_response.py">V1TrademarkSearchResponse</a></code>
- <code title="post /legal/v1/verify">client.legal.v1.<a href="./src/casedev/resources/legal/v1.py">verify</a>(\*\*<a href="src/casedev/types/legal/v1_verify_params.py">params</a>) -> <a href="./src/casedev/types/legal/v1_verify_response.py">V1VerifyResponse</a></code>

# Linc

## V1

### Sessions

Methods:

- <code title="post /linc/v1/sessions">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">create</a>(\*\*<a href="src/casedev/types/linc/v1/session_create_params.py">params</a>) -> None</code>
- <code title="delete /linc/v1/sessions/{id}">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">delete</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_delete_params.py">params</a>) -> None</code>
- <code title="post /linc/v1/sessions/{id}/cancel">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">cancel</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_cancel_params.py">params</a>) -> None</code>
- <code title="delete /linc/v1/sessions/{id}/index">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">delete_index</a>(id) -> None</code>
- <code title="delete /linc/v1/sessions/index">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">delete_owner_index</a>(\*\*<a href="src/casedev/types/linc/v1/session_delete_owner_index_params.py">params</a>) -> None</code>
- <code title="post /linc/v1/sessions/{id}/index">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">index</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_index_params.py">params</a>) -> None</code>
- <code title="post /linc/v1/sessions/{id}/events/ingest">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">ingest_events</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_ingest_events_params.py">params</a>) -> None</code>
- <code title="put /linc/v1/sessions/{id}/scope">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">replace_scope</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_replace_scope_params.py">params</a>) -> None</code>
- <code title="get /linc/v1/sessions/{id}/chunks">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">retrieve_chunks</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_retrieve_chunks_params.py">params</a>) -> None</code>
- <code title="get /linc/v1/sessions/{id}/events">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">retrieve_events</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_retrieve_events_params.py">params</a>) -> None</code>
- <code title="get /linc/v1/sessions/{id}/messages">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">retrieve_messages</a>(id, \*\*<a href="src/casedev/types/linc/v1/session_retrieve_messages_params.py">params</a>) -> None</code>
- <code title="get /linc/v1/sessions/{id}/state">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">retrieve_state</a>(id) -> None</code>
- <code title="post /linc/v1/sessions/search">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">search</a>(\*\*<a href="src/casedev/types/linc/v1/session_search_params.py">params</a>) -> None</code>
- <code title="post /linc/v1/sessions/{id}/rpc">client.linc.v1.sessions.<a href="./src/casedev/resources/linc/v1/sessions.py">send_rpc</a>(path_id, \*\*<a href="src/casedev/types/linc/v1/session_send_rpc_params.py">params</a>) -> None</code>

# Matters

## V1

Types:

```python
from casedev.types.matters import V1ListResponse, V1DeleteResponse
```

Methods:

- <code title="post /matters/v1">client.matters.v1.<a href="./src/casedev/resources/matters/v1/v1.py">create</a>(\*\*<a href="src/casedev/types/matters/v1_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}">client.matters.v1.<a href="./src/casedev/resources/matters/v1/v1.py">retrieve</a>(id) -> None</code>
- <code title="patch /matters/v1/{id}">client.matters.v1.<a href="./src/casedev/resources/matters/v1/v1.py">update</a>(id, \*\*<a href="src/casedev/types/matters/v1_update_params.py">params</a>) -> None</code>
- <code title="get /matters/v1">client.matters.v1.<a href="./src/casedev/resources/matters/v1/v1.py">list</a>(\*\*<a href="src/casedev/types/matters/v1_list_params.py">params</a>) -> <a href="./src/casedev/types/matters/v1_list_response.py">V1ListResponse</a></code>
- <code title="delete /matters/v1/{id}">client.matters.v1.<a href="./src/casedev/resources/matters/v1/v1.py">delete</a>(id) -> <a href="./src/casedev/types/matters/v1_delete_response.py">V1DeleteResponse</a></code>

### Purges

Types:

```python
from casedev.types.matters.v1 import PurgeRetrieveResponse
```

Methods:

- <code title="get /matters/v1/purges/{purgeId}">client.matters.v1.purges.<a href="./src/casedev/resources/matters/v1/purges.py">retrieve</a>(purge_id) -> <a href="./src/casedev/types/matters/v1/purge_retrieve_response.py">PurgeRetrieveResponse</a></code>

### ContentPurges

Types:

```python
from casedev.types.matters.v1 import ContentPurgeCreateResponse, ContentPurgeRetrieveResponse
```

Methods:

- <code title="post /matters/v1/{id}/content-purges">client.matters.v1.content_purges.<a href="./src/casedev/resources/matters/v1/content_purges.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/content_purge_create_params.py">params</a>) -> <a href="./src/casedev/types/matters/v1/content_purge_create_response.py">ContentPurgeCreateResponse</a></code>
- <code title="get /matters/v1/content-purges/{purgeId}">client.matters.v1.content_purges.<a href="./src/casedev/resources/matters/v1/content_purges.py">retrieve</a>(purge_id) -> <a href="./src/casedev/types/matters/v1/content_purge_retrieve_response.py">ContentPurgeRetrieveResponse</a></code>

### AgentTypes

Methods:

- <code title="post /matters/v1/agent-types">client.matters.v1.agent_types.<a href="./src/casedev/resources/matters/v1/agent_types.py">create</a>(\*\*<a href="src/casedev/types/matters/v1/agent_type_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/agent-types">client.matters.v1.agent_types.<a href="./src/casedev/resources/matters/v1/agent_types.py">list</a>(\*\*<a href="src/casedev/types/matters/v1/agent_type_list_params.py">params</a>) -> None</code>

### Parties

Types:

```python
from casedev.types.matters.v1 import PartyListResponse
```

Methods:

- <code title="post /matters/v1/parties">client.matters.v1.parties.<a href="./src/casedev/resources/matters/v1/parties.py">create</a>(\*\*<a href="src/casedev/types/matters/v1/party_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/parties/{partyId}">client.matters.v1.parties.<a href="./src/casedev/resources/matters/v1/parties.py">retrieve</a>(party_id) -> None</code>
- <code title="patch /matters/v1/parties/{partyId}">client.matters.v1.parties.<a href="./src/casedev/resources/matters/v1/parties.py">update</a>(party_id) -> None</code>
- <code title="get /matters/v1/parties">client.matters.v1.parties.<a href="./src/casedev/resources/matters/v1/parties.py">list</a>(\*\*<a href="src/casedev/types/matters/v1/party_list_params.py">params</a>) -> <a href="./src/casedev/types/matters/v1/party_list_response.py">PartyListResponse</a></code>

### Types

Methods:

- <code title="post /matters/v1/types">client.matters.v1.types.<a href="./src/casedev/resources/matters/v1/types.py">create</a>(\*\*<a href="src/casedev/types/matters/v1/type_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/types/{id}">client.matters.v1.types.<a href="./src/casedev/resources/matters/v1/types.py">retrieve</a>(id) -> None</code>
- <code title="patch /matters/v1/types/{id}">client.matters.v1.types.<a href="./src/casedev/resources/matters/v1/types.py">update</a>(id, \*\*<a href="src/casedev/types/matters/v1/type_update_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/types">client.matters.v1.types.<a href="./src/casedev/resources/matters/v1/types.py">list</a>(\*\*<a href="src/casedev/types/matters/v1/type_list_params.py">params</a>) -> None</code>

### Events

#### Subscriptions

Methods:

- <code title="post /matters/v1/{id}/events/subscriptions">client.matters.v1.events.subscriptions.<a href="./src/casedev/resources/matters/v1/events/subscriptions.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/events/subscription_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/events/subscriptions">client.matters.v1.events.subscriptions.<a href="./src/casedev/resources/matters/v1/events/subscriptions.py">list</a>(id) -> None</code>
- <code title="delete /matters/v1/{id}/events/subscriptions/{subscriptionId}">client.matters.v1.events.subscriptions.<a href="./src/casedev/resources/matters/v1/events/subscriptions.py">delete</a>(subscription_id, \*, id) -> None</code>

### Log

Types:

```python
from casedev.types.matters.v1 import LogExportResponse
```

Methods:

- <code title="post /matters/v1/{id}/log">client.matters.v1.log.<a href="./src/casedev/resources/matters/v1/log.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/log_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/log">client.matters.v1.log.<a href="./src/casedev/resources/matters/v1/log.py">list</a>(id, \*\*<a href="src/casedev/types/matters/v1/log_list_params.py">params</a>) -> None</code>
- <code title="post /matters/v1/{id}/log/export">client.matters.v1.log.<a href="./src/casedev/resources/matters/v1/log.py">export</a>(id, \*\*<a href="src/casedev/types/matters/v1/log_export_params.py">params</a>) -> <a href="./src/casedev/types/matters/v1/log_export_response.py">LogExportResponse</a></code>

### MatterParties

Methods:

- <code title="post /matters/v1/{id}/parties">client.matters.v1.matter_parties.<a href="./src/casedev/resources/matters/v1/matter_parties.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/matter_party_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/parties">client.matters.v1.matter_parties.<a href="./src/casedev/resources/matters/v1/matter_parties.py">list</a>(id) -> None</code>

### Shares

Methods:

- <code title="post /matters/v1/{id}/shares">client.matters.v1.shares.<a href="./src/casedev/resources/matters/v1/shares.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/share_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/shares">client.matters.v1.shares.<a href="./src/casedev/resources/matters/v1/shares.py">list</a>(id) -> None</code>
- <code title="delete /matters/v1/{id}/shares/{shareId}">client.matters.v1.shares.<a href="./src/casedev/resources/matters/v1/shares.py">delete</a>(share_id, \*, id) -> None</code>

### WorkItems

Types:

```python
from casedev.types.matters.v1 import WorkItemListResponse
```

Methods:

- <code title="post /matters/v1/{id}/work-items">client.matters.v1.work_items.<a href="./src/casedev/resources/matters/v1/work_items.py">create</a>(id, \*\*<a href="src/casedev/types/matters/v1/work_item_create_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/work-items/{workItemId}">client.matters.v1.work_items.<a href="./src/casedev/resources/matters/v1/work_items.py">retrieve</a>(work_item_id, \*, id) -> None</code>
- <code title="patch /matters/v1/{id}/work-items/{workItemId}">client.matters.v1.work_items.<a href="./src/casedev/resources/matters/v1/work_items.py">update</a>(work_item_id, \*, id, \*\*<a href="src/casedev/types/matters/v1/work_item_update_params.py">params</a>) -> None</code>
- <code title="get /matters/v1/{id}/work-items">client.matters.v1.work_items.<a href="./src/casedev/resources/matters/v1/work_items.py">list</a>(id, \*\*<a href="src/casedev/types/matters/v1/work_item_list_params.py">params</a>) -> <a href="./src/casedev/types/matters/v1/work_item_list_response.py">WorkItemListResponse</a></code>
- <code title="post /matters/v1/{id}/work-items/{workItemId}/decision">client.matters.v1.work_items.<a href="./src/casedev/resources/matters/v1/work_items.py">decide</a>(work_item_id, \*, id, \*\*<a href="src/casedev/types/matters/v1/work_item_decide_params.py">params</a>) -> None</code>

# Llm

Types:

```python
from casedev.types import LlmGetConfigResponse
```

Methods:

- <code title="get /llm/config">client.llm.<a href="./src/casedev/resources/llm/llm.py">get_config</a>() -> <a href="./src/casedev/types/llm_get_config_response.py">LlmGetConfigResponse</a></code>

## V1

Types:

```python
from casedev.types.llm import V1CreateEmbeddingResponse, V1ListModelsResponse
```

Methods:

- <code title="post /llm/v1/embeddings">client.llm.v1.<a href="./src/casedev/resources/llm/v1/v1.py">create_embedding</a>(\*\*<a href="src/casedev/types/llm/v1_create_embedding_params.py">params</a>) -> <a href="./src/casedev/types/llm/v1_create_embedding_response.py">V1CreateEmbeddingResponse</a></code>
- <code title="get /llm/v1/models">client.llm.v1.<a href="./src/casedev/resources/llm/v1/v1.py">list_models</a>() -> <a href="./src/casedev/types/llm/v1_list_models_response.py">V1ListModelsResponse</a></code>

### Chat

Types:

```python
from casedev.types.llm.v1 import ChatCreateCompletionResponse
```

Methods:

- <code title="post /llm/v1/chat/completions">client.llm.v1.chat.<a href="./src/casedev/resources/llm/v1/chat.py">create_completion</a>(\*\*<a href="src/casedev/types/llm/v1/chat_create_completion_params.py">params</a>) -> <a href="./src/casedev/types/llm/v1/chat_create_completion_response.py">ChatCreateCompletionResponse</a></code>

# Memory

## V1

Types:

```python
from casedev.types.memory import (
    V1CreateResponse,
    V1RetrieveResponse,
    V1ListResponse,
    V1DeleteResponse,
    V1DeleteAllResponse,
    V1SearchResponse,
)
```

Methods:

- <code title="post /memory/v1">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">create</a>(\*\*<a href="src/casedev/types/memory/v1_create_params.py">params</a>) -> <a href="./src/casedev/types/memory/v1_create_response.py">V1CreateResponse</a></code>
- <code title="get /memory/v1/{id}">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">retrieve</a>(id) -> <a href="./src/casedev/types/memory/v1_retrieve_response.py">V1RetrieveResponse</a></code>
- <code title="get /memory/v1">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">list</a>(\*\*<a href="src/casedev/types/memory/v1_list_params.py">params</a>) -> <a href="./src/casedev/types/memory/v1_list_response.py">V1ListResponse</a></code>
- <code title="delete /memory/v1/{id}">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">delete</a>(id) -> <a href="./src/casedev/types/memory/v1_delete_response.py">V1DeleteResponse</a></code>
- <code title="delete /memory/v1">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">delete_all</a>(\*\*<a href="src/casedev/types/memory/v1_delete_all_params.py">params</a>) -> <a href="./src/casedev/types/memory/v1_delete_all_response.py">V1DeleteAllResponse</a></code>
- <code title="post /memory/v1/search">client.memory.v1.<a href="./src/casedev/resources/memory/v1.py">search</a>(\*\*<a href="src/casedev/types/memory/v1_search_params.py">params</a>) -> <a href="./src/casedev/types/memory/v1_search_response.py">V1SearchResponse</a></code>

# Media

## V1

### Clips

Methods:

- <code title="post /media/v1/clips">client.media.v1.clips.<a href="./src/casedev/resources/media/v1/clips.py">create</a>() -> None</code>
- <code title="get /media/v1/clips/{id}">client.media.v1.clips.<a href="./src/casedev/resources/media/v1/clips.py">retrieve</a>(id) -> None</code>

### Transcripts

#### Search

Methods:

- <code title="post /media/v1/transcripts/search">client.media.v1.transcripts.search.<a href="./src/casedev/resources/media/v1/transcripts/search.py">create</a>() -> None</code>

#### Retrieve

Types:

```python
from casedev.types.media.v1.transcripts import RetrieveCreateResponse
```

Methods:

- <code title="post /media/v1/transcripts/retrieve">client.media.v1.transcripts.retrieve.<a href="./src/casedev/resources/media/v1/transcripts/retrieve.py">create</a>(\*\*<a href="src/casedev/types/media/v1/transcripts/retrieve_create_params.py">params</a>) -> <a href="./src/casedev/types/media/v1/transcripts/retrieve_create_response.py">RetrieveCreateResponse</a></code>

# Ocr

## V1

Types:

```python
from casedev.types.ocr import V1RetrieveResponse, V1ProcessResponse
```

Methods:

- <code title="get /ocr/v1/{id}">client.ocr.v1.<a href="./src/casedev/resources/ocr/v1.py">retrieve</a>(id, \*\*<a href="src/casedev/types/ocr/v1_retrieve_params.py">params</a>) -> <a href="./src/casedev/types/ocr/v1_retrieve_response.py">V1RetrieveResponse</a></code>
- <code title="get /ocr/v1/{id}/download/{type}">client.ocr.v1.<a href="./src/casedev/resources/ocr/v1.py">download</a>(type, \*, id) -> BinaryAPIResponse</code>
- <code title="post /ocr/v1/process">client.ocr.v1.<a href="./src/casedev/resources/ocr/v1.py">process</a>(\*\*<a href="src/casedev/types/ocr/v1_process_params.py">params</a>) -> <a href="./src/casedev/types/ocr/v1_process_response.py">V1ProcessResponse</a></code>

# Privilege

## V1

Types:

```python
from casedev.types.privilege import V1DetectResponse
```

Methods:

- <code title="post /privilege/v1/detect">client.privilege.v1.<a href="./src/casedev/resources/privilege/v1.py">detect</a>(\*\*<a href="src/casedev/types/privilege/v1_detect_params.py">params</a>) -> <a href="./src/casedev/types/privilege/v1_detect_response.py">V1DetectResponse</a></code>

# Skills

Types:

```python
from casedev.types import (
    ReadResponseFileBundle,
    ReadResponseRootBundle,
    SkillCreateResponse,
    SkillUpdateResponse,
    SkillDeleteResponse,
    SkillCatalogResponse,
    SkillExportResponse,
    SkillReadResponse,
    SkillResolveResponse,
)
```

Methods:

- <code title="post /skills">client.skills.<a href="./src/casedev/resources/skills/skills.py">create</a>(\*\*<a href="src/casedev/types/skill_create_params.py">params</a>) -> <a href="./src/casedev/types/skill_create_response.py">SkillCreateResponse</a></code>
- <code title="put /skills/{slug}">client.skills.<a href="./src/casedev/resources/skills/skills.py">update</a>(path_slug, \*\*<a href="src/casedev/types/skill_update_params.py">params</a>) -> <a href="./src/casedev/types/skill_update_response.py">SkillUpdateResponse</a></code>
- <code title="delete /skills/{slug}">client.skills.<a href="./src/casedev/resources/skills/skills.py">delete</a>(slug) -> <a href="./src/casedev/types/skill_delete_response.py">SkillDeleteResponse</a></code>
- <code title="get /skills/catalog">client.skills.<a href="./src/casedev/resources/skills/skills.py">catalog</a>(\*\*<a href="src/casedev/types/skill_catalog_params.py">params</a>) -> <a href="./src/casedev/types/skill_catalog_response.py">SkillCatalogResponse</a></code>
- <code title="get /skills/{slug}/export">client.skills.<a href="./src/casedev/resources/skills/skills.py">export</a>(slug, \*\*<a href="src/casedev/types/skill_export_params.py">params</a>) -> <a href="./src/casedev/types/skill_export_response.py">SkillExportResponse</a></code>
- <code title="get /skills/{slug}">client.skills.<a href="./src/casedev/resources/skills/skills.py">read</a>(slug) -> <a href="./src/casedev/types/skill_read_response.py">SkillReadResponse</a></code>
- <code title="get /skills/resolve">client.skills.<a href="./src/casedev/resources/skills/skills.py">resolve</a>(\*\*<a href="src/casedev/types/skill_resolve_params.py">params</a>) -> <a href="./src/casedev/types/skill_resolve_response.py">SkillResolveResponse</a></code>

## Custom

Types:

```python
from casedev.types.skills import CustomListResponse
```

Methods:

- <code title="get /skills/custom">client.skills.custom.<a href="./src/casedev/resources/skills/custom.py">list</a>(\*\*<a href="src/casedev/types/skills/custom_list_params.py">params</a>) -> <a href="./src/casedev/types/skills/custom_list_response.py">CustomListResponse</a></code>

# Search

## V1

Types:

```python
from casedev.types.search import (
    V1AnswerResponse,
    V1ContentsResponse,
    V1SearchResponse,
    V1SimilarResponse,
)
```

Methods:

- <code title="post /search/v1/answer">client.search.v1.<a href="./src/casedev/resources/search/v1.py">answer</a>(\*\*<a href="src/casedev/types/search/v1_answer_params.py">params</a>) -> <a href="./src/casedev/types/search/v1_answer_response.py">V1AnswerResponse</a></code>
- <code title="post /search/v1/contents">client.search.v1.<a href="./src/casedev/resources/search/v1.py">contents</a>(\*\*<a href="src/casedev/types/search/v1_contents_params.py">params</a>) -> <a href="./src/casedev/types/search/v1_contents_response.py">V1ContentsResponse</a></code>
- <code title="post /search/v1/search">client.search.v1.<a href="./src/casedev/resources/search/v1.py">search</a>(\*\*<a href="src/casedev/types/search/v1_search_params.py">params</a>) -> <a href="./src/casedev/types/search/v1_search_response.py">V1SearchResponse</a></code>
- <code title="post /search/v1/similar">client.search.v1.<a href="./src/casedev/resources/search/v1.py">similar</a>(\*\*<a href="src/casedev/types/search/v1_similar_params.py">params</a>) -> <a href="./src/casedev/types/search/v1_similar_response.py">V1SimilarResponse</a></code>

# Translate

## V1

Types:

```python
from casedev.types.translate import (
    V1DetectResponse,
    V1ListLanguagesResponse,
    V1TranslateResponse,
    V1TranslateDocumentResponse,
)
```

Methods:

- <code title="post /translate/v1/detect">client.translate.v1.<a href="./src/casedev/resources/translate/v1/v1.py">detect</a>(\*\*<a href="src/casedev/types/translate/v1_detect_params.py">params</a>) -> <a href="./src/casedev/types/translate/v1_detect_response.py">V1DetectResponse</a></code>
- <code title="get /translate/v1/languages">client.translate.v1.<a href="./src/casedev/resources/translate/v1/v1.py">list_languages</a>(\*\*<a href="src/casedev/types/translate/v1_list_languages_params.py">params</a>) -> <a href="./src/casedev/types/translate/v1_list_languages_response.py">V1ListLanguagesResponse</a></code>
- <code title="post /translate/v1/translate">client.translate.v1.<a href="./src/casedev/resources/translate/v1/v1.py">translate</a>(\*\*<a href="src/casedev/types/translate/v1_translate_params.py">params</a>) -> <a href="./src/casedev/types/translate/v1_translate_response.py">V1TranslateResponse</a></code>
- <code title="post /translate/v1/document">client.translate.v1.<a href="./src/casedev/resources/translate/v1/v1.py">translate_document</a>(\*\*<a href="src/casedev/types/translate/v1_translate_document_params.py">params</a>) -> <a href="./src/casedev/types/translate/v1_translate_document_response.py">V1TranslateDocumentResponse</a></code>

### Jobs

Types:

```python
from casedev.types.translate.v1 import JobRetrieveResponse
```

Methods:

- <code title="get /translate/v1/jobs/{id}">client.translate.v1.jobs.<a href="./src/casedev/resources/translate/v1/jobs.py">retrieve</a>(id) -> <a href="./src/casedev/types/translate/v1/job_retrieve_response.py">JobRetrieveResponse</a></code>
- <code title="get /translate/v1/jobs/{id}/download">client.translate.v1.jobs.<a href="./src/casedev/resources/translate/v1/jobs.py">download</a>(id) -> BinaryAPIResponse</code>

# Usage

## V1

Methods:

- <code title="get /usage/v1">client.usage.v1.<a href="./src/casedev/resources/usage/v1/v1.py">retrieve</a>(\*\*<a href="src/casedev/types/usage/v1_retrieve_params.py">params</a>) -> None</code>

### Subscriptions

Methods:

- <code title="post /usage/v1/subscriptions">client.usage.v1.subscriptions.<a href="./src/casedev/resources/usage/v1/subscriptions.py">create</a>(\*\*<a href="src/casedev/types/usage/v1/subscription_create_params.py">params</a>) -> None</code>
- <code title="patch /usage/v1/subscriptions/{subscriptionId}">client.usage.v1.subscriptions.<a href="./src/casedev/resources/usage/v1/subscriptions.py">update</a>(subscription_id, \*\*<a href="src/casedev/types/usage/v1/subscription_update_params.py">params</a>) -> None</code>
- <code title="get /usage/v1/subscriptions">client.usage.v1.subscriptions.<a href="./src/casedev/resources/usage/v1/subscriptions.py">list</a>() -> None</code>
- <code title="delete /usage/v1/subscriptions/{subscriptionId}">client.usage.v1.subscriptions.<a href="./src/casedev/resources/usage/v1/subscriptions.py">delete</a>(subscription_id) -> None</code>
- <code title="post /usage/v1/subscriptions/{subscriptionId}/test">client.usage.v1.subscriptions.<a href="./src/casedev/resources/usage/v1/subscriptions.py">test</a>(subscription_id, \*\*<a href="src/casedev/types/usage/v1/subscription_test_params.py">params</a>) -> None</code>

# Vault

Types:

```python
from casedev.types import (
    VaultCreateResponse,
    VaultRetrieveResponse,
    VaultUpdateResponse,
    VaultListResponse,
    VaultDeleteResponse,
    VaultConfirmUploadResponse,
    VaultIngestResponse,
    VaultSearchResponse,
    VaultUploadResponse,
)
```

Methods:

- <code title="post /vault">client.vault.<a href="./src/casedev/resources/vault/vault.py">create</a>(\*\*<a href="src/casedev/types/vault_create_params.py">params</a>) -> <a href="./src/casedev/types/vault_create_response.py">VaultCreateResponse</a></code>
- <code title="get /vault/{id}">client.vault.<a href="./src/casedev/resources/vault/vault.py">retrieve</a>(id) -> <a href="./src/casedev/types/vault_retrieve_response.py">VaultRetrieveResponse</a></code>
- <code title="patch /vault/{id}">client.vault.<a href="./src/casedev/resources/vault/vault.py">update</a>(id, \*\*<a href="src/casedev/types/vault_update_params.py">params</a>) -> <a href="./src/casedev/types/vault_update_response.py">VaultUpdateResponse</a></code>
- <code title="get /vault">client.vault.<a href="./src/casedev/resources/vault/vault.py">list</a>(\*\*<a href="src/casedev/types/vault_list_params.py">params</a>) -> <a href="./src/casedev/types/vault_list_response.py">VaultListResponse</a></code>
- <code title="delete /vault/{id}">client.vault.<a href="./src/casedev/resources/vault/vault.py">delete</a>(id, \*\*<a href="src/casedev/types/vault_delete_params.py">params</a>) -> <a href="./src/casedev/types/vault_delete_response.py">VaultDeleteResponse</a></code>
- <code title="post /vault/{id}/upload/{objectId}/confirm">client.vault.<a href="./src/casedev/resources/vault/vault.py">confirm_upload</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault_confirm_upload_params.py">params</a>) -> <a href="./src/casedev/types/vault_confirm_upload_response.py">VaultConfirmUploadResponse</a></code>
- <code title="post /vault/{id}/ingest/{objectId}">client.vault.<a href="./src/casedev/resources/vault/vault.py">ingest</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault_ingest_params.py">params</a>) -> <a href="./src/casedev/types/vault_ingest_response.py">VaultIngestResponse</a></code>
- <code title="post /vault/{id}/search">client.vault.<a href="./src/casedev/resources/vault/vault.py">search</a>(id, \*\*<a href="src/casedev/types/vault_search_params.py">params</a>) -> <a href="./src/casedev/types/vault_search_response.py">VaultSearchResponse</a></code>
- <code title="post /vault/{id}/upload">client.vault.<a href="./src/casedev/resources/vault/vault.py">upload</a>(id, \*\*<a href="src/casedev/types/vault_upload_params.py">params</a>) -> <a href="./src/casedev/types/vault_upload_response.py">VaultUploadResponse</a></code>

## Assemblies

Types:

```python
from casedev.types.vault import AssemblyCreateResponse, AssemblyRetrieveResponse
```

Methods:

- <code title="post /vault/{id}/assemblies">client.vault.assemblies.<a href="./src/casedev/resources/vault/assemblies.py">create</a>(id, \*\*<a href="src/casedev/types/vault/assembly_create_params.py">params</a>) -> <a href="./src/casedev/types/vault/assembly_create_response.py">AssemblyCreateResponse</a></code>
- <code title="get /vault/{id}/assemblies/{assemblyId}">client.vault.assemblies.<a href="./src/casedev/resources/vault/assemblies.py">retrieve</a>(assembly_id, \*, id) -> <a href="./src/casedev/types/vault/assembly_retrieve_response.py">AssemblyRetrieveResponse</a></code>

## Zips

Types:

```python
from casedev.types.vault import ZipCreateResponse, ZipRetrieveResponse
```

Methods:

- <code title="post /vault/{id}/zips">client.vault.zips.<a href="./src/casedev/resources/vault/zips.py">create</a>(id, \*\*<a href="src/casedev/types/vault/zip_create_params.py">params</a>) -> <a href="./src/casedev/types/vault/zip_create_response.py">ZipCreateResponse</a></code>
- <code title="get /vault/{id}/zips/{zipId}">client.vault.zips.<a href="./src/casedev/resources/vault/zips.py">retrieve</a>(zip_id, \*, id) -> <a href="./src/casedev/types/vault/zip_retrieve_response.py">ZipRetrieveResponse</a></code>

## Folders

Types:

```python
from casedev.types.vault import FolderCreateResponse, FolderListResponse, FolderMoveResponse
```

Methods:

- <code title="post /vault/{id}/folders">client.vault.folders.<a href="./src/casedev/resources/vault/folders.py">create</a>(id, \*\*<a href="src/casedev/types/vault/folder_create_params.py">params</a>) -> <a href="./src/casedev/types/vault/folder_create_response.py">FolderCreateResponse</a></code>
- <code title="get /vault/{id}/folders">client.vault.folders.<a href="./src/casedev/resources/vault/folders.py">list</a>(id) -> <a href="./src/casedev/types/vault/folder_list_response.py">FolderListResponse</a></code>
- <code title="patch /vault/{id}/folders">client.vault.folders.<a href="./src/casedev/resources/vault/folders.py">move</a>(id, \*\*<a href="src/casedev/types/vault/folder_move_params.py">params</a>) -> <a href="./src/casedev/types/vault/folder_move_response.py">FolderMoveResponse</a></code>

## Events

### Subscriptions

Methods:

- <code title="post /vault/{id}/events/subscriptions">client.vault.events.subscriptions.<a href="./src/casedev/resources/vault/events/subscriptions.py">create</a>(id, \*\*<a href="src/casedev/types/vault/events/subscription_create_params.py">params</a>) -> None</code>
- <code title="patch /vault/{id}/events/subscriptions/{subscriptionId}">client.vault.events.subscriptions.<a href="./src/casedev/resources/vault/events/subscriptions.py">update</a>(subscription_id, \*, id, \*\*<a href="src/casedev/types/vault/events/subscription_update_params.py">params</a>) -> None</code>
- <code title="get /vault/{id}/events/subscriptions">client.vault.events.subscriptions.<a href="./src/casedev/resources/vault/events/subscriptions.py">list</a>(id) -> None</code>
- <code title="delete /vault/{id}/events/subscriptions/{subscriptionId}">client.vault.events.subscriptions.<a href="./src/casedev/resources/vault/events/subscriptions.py">delete</a>(subscription_id, \*, id) -> None</code>
- <code title="post /vault/{id}/events/subscriptions/{subscriptionId}/test">client.vault.events.subscriptions.<a href="./src/casedev/resources/vault/events/subscriptions.py">test</a>(subscription_id, \*, id, \*\*<a href="src/casedev/types/vault/events/subscription_test_params.py">params</a>) -> None</code>

## Groups

Methods:

- <code title="post /vault/groups">client.vault.groups.<a href="./src/casedev/resources/vault/groups.py">create</a>(\*\*<a href="src/casedev/types/vault/group_create_params.py">params</a>) -> None</code>
- <code title="patch /vault/groups/{groupId}">client.vault.groups.<a href="./src/casedev/resources/vault/groups.py">update</a>(group_id, \*\*<a href="src/casedev/types/vault/group_update_params.py">params</a>) -> None</code>
- <code title="get /vault/groups">client.vault.groups.<a href="./src/casedev/resources/vault/groups.py">list</a>() -> None</code>
- <code title="delete /vault/groups/{groupId}">client.vault.groups.<a href="./src/casedev/resources/vault/groups.py">delete</a>(group_id) -> None</code>

## Multipart

Types:

```python
from casedev.types.vault import (
    MultipartCompleteResponse,
    MultipartGetPartURLsResponse,
    MultipartInitResponse,
)
```

Methods:

- <code title="post /vault/{id}/multipart/abort">client.vault.multipart.<a href="./src/casedev/resources/vault/multipart.py">abort</a>(id, \*\*<a href="src/casedev/types/vault/multipart_abort_params.py">params</a>) -> None</code>
- <code title="post /vault/{id}/multipart/complete">client.vault.multipart.<a href="./src/casedev/resources/vault/multipart.py">complete</a>(id, \*\*<a href="src/casedev/types/vault/multipart_complete_params.py">params</a>) -> <a href="./src/casedev/types/vault/multipart_complete_response.py">MultipartCompleteResponse</a></code>
- <code title="post /vault/{id}/multipart/part-urls">client.vault.multipart.<a href="./src/casedev/resources/vault/multipart.py">get_part_urls</a>(id, \*\*<a href="src/casedev/types/vault/multipart_get_part_urls_params.py">params</a>) -> <a href="./src/casedev/types/vault/multipart_get_part_urls_response.py">MultipartGetPartURLsResponse</a></code>
- <code title="post /vault/{id}/multipart/init">client.vault.multipart.<a href="./src/casedev/resources/vault/multipart.py">init</a>(id, \*\*<a href="src/casedev/types/vault/multipart_init_params.py">params</a>) -> <a href="./src/casedev/types/vault/multipart_init_response.py">MultipartInitResponse</a></code>

## Objects

Types:

```python
from casedev.types.vault import (
    ObjectRetrieveResponse,
    ObjectUpdateResponse,
    ObjectListResponse,
    ObjectDeleteResponse,
    ObjectAppendResponse,
    ObjectCreatePresignedURLResponse,
    ObjectGetChunksResponse,
    ObjectGetOcrWordsResponse,
    ObjectGetPagesResponse,
    ObjectGetTextResponse,
    ObjectMergeResponse,
    ObjectMoveResponse,
    ObjectOrganizeResponse,
)
```

Methods:

- <code title="get /vault/{id}/objects/{objectId}">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">retrieve</a>(object_id, \*, id) -> <a href="./src/casedev/types/vault/object_retrieve_response.py">ObjectRetrieveResponse</a></code>
- <code title="patch /vault/{id}/objects/{objectId}">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">update</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_update_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_update_response.py">ObjectUpdateResponse</a></code>
- <code title="get /vault/{id}/objects">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">list</a>(id, \*\*<a href="src/casedev/types/vault/object_list_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_list_response.py">ObjectListResponse</a></code>
- <code title="delete /vault/{id}/objects/{objectId}">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">delete</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_delete_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_delete_response.py">ObjectDeleteResponse</a></code>
- <code title="post /vault/{id}/objects/{objectId}/append">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">append</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_append_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_append_response.py">ObjectAppendResponse</a></code>
- <code title="post /vault/{id}/objects/{objectId}/presigned-url">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">create_presigned_url</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_create_presigned_url_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_create_presigned_url_response.py">ObjectCreatePresignedURLResponse</a></code>
- <code title="get /vault/{id}/objects/{objectId}/download">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">download</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_download_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /vault/{id}/objects/{objectId}/chunks">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">get_chunks</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_get_chunks_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_get_chunks_response.py">ObjectGetChunksResponse</a></code>
- <code title="get /vault/{id}/objects/{objectId}/ocr-words">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">get_ocr_words</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_get_ocr_words_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_get_ocr_words_response.py">ObjectGetOcrWordsResponse</a></code>
- <code title="get /vault/{id}/objects/{objectId}/pages">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">get_pages</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_get_pages_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_get_pages_response.py">ObjectGetPagesResponse</a></code>
- <code title="get /vault/{id}/objects/{objectId}/text">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">get_text</a>(object_id, \*, id) -> <a href="./src/casedev/types/vault/object_get_text_response.py">ObjectGetTextResponse</a></code>
- <code title="post /vault/{id}/objects/merge">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">merge</a>(id, \*\*<a href="src/casedev/types/vault/object_merge_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_merge_response.py">ObjectMergeResponse</a></code>
- <code title="post /vault/{id}/objects/move">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">move</a>(id, \*\*<a href="src/casedev/types/vault/object_move_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_move_response.py">ObjectMoveResponse</a></code>
- <code title="post /vault/{id}/objects/organize">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">organize</a>(id, \*\*<a href="src/casedev/types/vault/object_organize_params.py">params</a>) -> <a href="./src/casedev/types/vault/object_organize_response.py">ObjectOrganizeResponse</a></code>
- <code title="post /vault/{id}/objects/{objectId}/pdf">client.vault.objects.<a href="./src/casedev/resources/vault/objects.py">to_pdf</a>(object_id, \*, id, \*\*<a href="src/casedev/types/vault/object_to_pdf_params.py">params</a>) -> None</code>

## Memory

Types:

```python
from casedev.types.vault import MemoryCreateResponse, MemoryListResponse, MemorySearchResponse
```

Methods:

- <code title="post /vault/{id}/memory">client.vault.memory.<a href="./src/casedev/resources/vault/memory.py">create</a>(id, \*\*<a href="src/casedev/types/vault/memory_create_params.py">params</a>) -> <a href="./src/casedev/types/vault/memory_create_response.py">MemoryCreateResponse</a></code>
- <code title="patch /vault/{id}/memory/{entryId}">client.vault.memory.<a href="./src/casedev/resources/vault/memory.py">update</a>(entry_id, \*, id, \*\*<a href="src/casedev/types/vault/memory_update_params.py">params</a>) -> None</code>
- <code title="get /vault/{id}/memory">client.vault.memory.<a href="./src/casedev/resources/vault/memory.py">list</a>(id) -> <a href="./src/casedev/types/vault/memory_list_response.py">MemoryListResponse</a></code>
- <code title="delete /vault/{id}/memory/{entryId}">client.vault.memory.<a href="./src/casedev/resources/vault/memory.py">delete</a>(entry_id, \*, id) -> None</code>
- <code title="post /vault/{id}/memory/search">client.vault.memory.<a href="./src/casedev/resources/vault/memory.py">search</a>(id, \*\*<a href="src/casedev/types/vault/memory_search_params.py">params</a>) -> <a href="./src/casedev/types/vault/memory_search_response.py">MemorySearchResponse</a></code>

# Voice

## Streaming

Types:

```python
from casedev.types.voice import StreamingGetURLResponse
```

Methods:

- <code title="get /voice/streaming/url">client.voice.streaming.<a href="./src/casedev/resources/voice/streaming.py">get_url</a>() -> <a href="./src/casedev/types/voice/streaming_get_url_response.py">StreamingGetURLResponse</a></code>

## BoostList

Types:

```python
from casedev.types.voice import BoostListExtractResponse, BoostListGenerateResponse
```

Methods:

- <code title="post /voice/boost-list/extract">client.voice.boost_list.<a href="./src/casedev/resources/voice/boost_list.py">extract</a>(\*\*<a href="src/casedev/types/voice/boost_list_extract_params.py">params</a>) -> <a href="./src/casedev/types/voice/boost_list_extract_response.py">BoostListExtractResponse</a></code>
- <code title="post /voice/boost-list/generate">client.voice.boost_list.<a href="./src/casedev/resources/voice/boost_list.py">generate</a>(\*\*<a href="src/casedev/types/voice/boost_list_generate_params.py">params</a>) -> <a href="./src/casedev/types/voice/boost_list_generate_response.py">BoostListGenerateResponse</a></code>

## Transcription

Types:

```python
from casedev.types.voice import TranscriptionCreateResponse, TranscriptionRetrieveResponse
```

Methods:

- <code title="post /voice/transcription">client.voice.transcription.<a href="./src/casedev/resources/voice/transcription.py">create</a>(\*\*<a href="src/casedev/types/voice/transcription_create_params.py">params</a>) -> <a href="./src/casedev/types/voice/transcription_create_response.py">TranscriptionCreateResponse</a></code>
- <code title="get /voice/transcription/{id}">client.voice.transcription.<a href="./src/casedev/resources/voice/transcription.py">retrieve</a>(id, \*\*<a href="src/casedev/types/voice/transcription_retrieve_params.py">params</a>) -> <a href="./src/casedev/types/voice/transcription_retrieve_response.py">TranscriptionRetrieveResponse</a></code>
- <code title="delete /voice/transcription/{id}">client.voice.transcription.<a href="./src/casedev/resources/voice/transcription.py">delete</a>(id) -> None</code>

## V1

Types:

```python
from casedev.types.voice import V1ListVoicesResponse
```

Methods:

- <code title="get /voice/v1/voices">client.voice.v1.<a href="./src/casedev/resources/voice/v1/v1.py">list_voices</a>(\*\*<a href="src/casedev/types/voice/v1_list_voices_params.py">params</a>) -> <a href="./src/casedev/types/voice/v1_list_voices_response.py">V1ListVoicesResponse</a></code>

### Speak

Methods:

- <code title="post /voice/v1/speak">client.voice.v1.speak.<a href="./src/casedev/resources/voice/v1/speak.py">create</a>(\*\*<a href="src/casedev/types/voice/v1/speak_create_params.py">params</a>) -> BinaryAPIResponse</code>

# Webhooks

## V1

### Endpoints

Types:

```python
from casedev.types.webhooks.v1 import EndpointCreateResponse
```

Methods:

- <code title="post /webhooks/v1/endpoints">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">create</a>(\*\*<a href="src/casedev/types/webhooks/v1/endpoint_create_params.py">params</a>) -> <a href="./src/casedev/types/webhooks/v1/endpoint_create_response.py">EndpointCreateResponse</a></code>
- <code title="get /webhooks/v1/endpoints/{id}">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">retrieve</a>(id) -> None</code>
- <code title="patch /webhooks/v1/endpoints/{id}">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">update</a>(id, \*\*<a href="src/casedev/types/webhooks/v1/endpoint_update_params.py">params</a>) -> None</code>
- <code title="get /webhooks/v1/endpoints">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">list</a>(\*\*<a href="src/casedev/types/webhooks/v1/endpoint_list_params.py">params</a>) -> None</code>
- <code title="delete /webhooks/v1/endpoints/{id}">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">delete</a>(id) -> None</code>
- <code title="post /webhooks/v1/endpoints/{id}/rotate_secret">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">rotate_secret</a>(id, \*\*<a href="src/casedev/types/webhooks/v1/endpoint_rotate_secret_params.py">params</a>) -> None</code>
- <code title="post /webhooks/v1/endpoints/{id}/test">client.webhooks.v1.endpoints.<a href="./src/casedev/resources/webhooks/v1/endpoints.py">test</a>(id, \*\*<a href="src/casedev/types/webhooks/v1/endpoint_test_params.py">params</a>) -> None</code>

### Deliveries

Methods:

- <code title="get /webhooks/v1/deliveries/{id}">client.webhooks.v1.deliveries.<a href="./src/casedev/resources/webhooks/v1/deliveries.py">retrieve</a>(id) -> None</code>
- <code title="get /webhooks/v1/deliveries">client.webhooks.v1.deliveries.<a href="./src/casedev/resources/webhooks/v1/deliveries.py">list</a>(\*\*<a href="src/casedev/types/webhooks/v1/delivery_list_params.py">params</a>) -> None</code>
- <code title="post /webhooks/v1/deliveries/{id}/replay">client.webhooks.v1.deliveries.<a href="./src/casedev/resources/webhooks/v1/deliveries.py">replay</a>(id, \*\*<a href="src/casedev/types/webhooks/v1/delivery_replay_params.py">params</a>) -> None</code>

### EventTypes

Methods:

- <code title="get /webhooks/v1/event_types">client.webhooks.v1.event_types.<a href="./src/casedev/resources/webhooks/v1/event_types.py">list</a>() -> None</code>
