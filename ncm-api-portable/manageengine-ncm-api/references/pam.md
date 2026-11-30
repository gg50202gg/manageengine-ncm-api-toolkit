# NCM REST API — PAM

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html （15 個 API）

## 目錄

- [Configure Password Manager](#configurepasswordmanager) — `POST /api/json/pam/configure`
- [Generate Application Token](#generateapplicationtoken) — `POST /api/json/pam/generateAppToken`
- [Get Password Manager Settings](#getpasswordmanagersettings) — `GET /api/json/pam/getSettings`
- [Sync Device Passwords from PAM](#syncdevicepasswordsfrompam) — `POST /api/json/pam/sync`
- [Delete PAM Integration](#deletepamintegration) — `POST /api/json/pam/delete`
- [Test PAM Connectivity](#testpamconnectivity) — `POST /api/json/pam/test`
- [Update PAM Integration Status](#updatepamintegrationstatus) — `POST /api/json/pam/updatePAMStatus`
- [Retrieve PAM Users](#retrievepamusers) — `GET /api/json/pam/getUsers`
- [Schedule PAM Tasks](#schedulepamtasks) — `POST /api/json/pam/schedule`
- [Get PAM Task Details](#getpamtaskdetails) — `GET /api/json/pam/getSchedule`
- [PAM Configuration Status](#pamconfigurationstatus) — `GET /api/json/pam/isPAMConfigured`
- [Retrieve Sync Operations](#retrievesyncoperations) — `GET /api/json/pam/getSyncTasks`
- [Retrieve Sync Operation Accounts](#retrievesyncoperationaccounts) — `GET /api/json/pam/getSyncAccounts`
- [Retrieve Synced Resources](#retrievesyncedresources) — `GET /api/json/pam/getSharedResources`
- [Retrieve Shared Accounts for Resource](#retrievesharedaccountsforresource) — `GET /api/json/pam/getSharedAccounts`

<a id="configurepasswordmanager"></a>
## Configure Password Manager

- **Endpoint**: `configure`
- **Method**: `POST`
- **Path**: `/api/json/pam/configure`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#configurepasswordmanager

Configures or updates PAM integration settings in NCM

**範例 URL**

```
http://localhost:8060/api/json/pam/configure?apiKey=********&protocol=https&server_name=pam-1234&server_port=8282&enabled=true&auth_token=********&app_server_name=NetworkConfigurationManager&service_name=PAM360
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| protocol | Protocol used for PAM connection. Use https for secure communication | - | ^(http\|https)$ | yes |
| server_name | Hostname or IP address of the PAM server | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | yes |
| server_port | Port number used to connect to the PAM server | - | ^([1-9][0-9]{0,3}\|[1-5][0-9]{4}\|6[0-4][0-9]{3}\|65[0-4][0-9]{2}\|655[0-2][0-9]\|6553[0-5])$ | yes |
| enabled | Indicates whether PAM integration is enabled | boolean | - | yes |
| auth_token | Authentication token used to authorize requests to the PAM server | - | [p{L}p{N}-_s]+ | yes |
| app_server_name | Unique name used to map NCM with the PAM360 service. Identifies the ITOM application in PAM360. | - | ^([A-Za-z0-9._s])+$ | yes |
| service_name | Name of the password manager to be configured | - | ^(PMP\|PAM360\|CYBERARK)$ | yes |

**範例回應** (HTTP 200)

```json
{"test_connection":true,"statusMsg":"PAM360 settings configured successfully","connection_msg":"Verification success, Now you can proceed further.","isSuccess":true}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="generateapplicationtoken"></a>
## Generate Application Token

- **Endpoint**: `generateAppToken`
- **Method**: `POST`
- **Path**: `/api/json/pam/generateAppToken`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#generateapplicationtoken

Generates a token in NCM to be provided to PAM for integration

**範例 URL**

```
http://localhost:8060/api/json/pam/generateAppToken?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Successfully generated PAM Auth Token",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpasswordmanagersettings"></a>
## Get Password Manager Settings

- **Endpoint**: `getSettings`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpasswordmanagersettings

Retrieves the current PAM integration settings from NCM

**範例 URL**

```
http://localhost:8060/api/json/pam/getSettings?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
  "PAM_CONFIGURED_SUCCESS": {
    "server_name": "test-123",
    "service_name": "PAM360",
    "itom_host": "10.5.X.X",
    "itom_port": "8061",
    "protocol": "https",
    "server_port": 8282,
    "pamConfigured": true,
    "enabled": true,
    "app_connection_status": true,
    "last_connection_status": true,
    "last_connection_message": "Verification success, Now you can proceed further.",
    "pamTokenGenerated": true,
    "auth_token": "not_to_display",
    "app_server_name": "TestNew",
    "additional_details": [
      {
        "key": "auth_token",
        "value": "not_to_display",
        "is_secured": true
      },
      {
        "key": "app_server_name",
        "value": "TestNew",
        "is_secured": false
      }
    ],
    "isSuccess": true
  },

  "PAM_CONFIGURED_CONNECTION_FAILED": {
    "server_name": "test-123",
    "service_name": "PAM360",
    "itom_host": "10.5.X.X",
    "itom_port": "8061",
    "protocol": "https",
    "server_port": 8282,
    "pamConfigured": true,
    "enabled": true,
    "app_connection_status": true,
    "last_connection_status": false,
    "last_connection_message": "Sync failed. Please check the provided data are correct.",
    "app_connection_message": "Application server name has been mapped incorrectly, preventing password retrieval.",
    "pamTokenGenerated": true,
    "auth_token": "not_to_display",
    "app_server_name": "TestNCM",
    "additional_details": [
      {
        "key": "auth_token",
        "value": "not_to_display",
        "is_secured": true
      },
      {
        "key": "app_server_name",
        "value": "TestNCM",
        "is_secured": false
      }
    ],
    "isSuccess": true
... (截斷，完整共 62 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="syncdevicepasswordsfrompam"></a>
## Sync Device Passwords from PAM

- **Endpoint**: `sync`
- **Method**: `POST`
- **Path**: `/api/json/pam/sync`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#syncdevicepasswordsfrompam

Syncs passwords of associated device accounts from NCM to PAM

**範例 URL**

```
http://localhost:8060/api/json/pam/sync?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Sync initiated with PAM360. Please navigate to Action > View Sync Report for details.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletepamintegration"></a>
## Delete PAM Integration

- **Endpoint**: `delete`
- **Method**: `POST`
- **Path**: `/api/json/pam/delete`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#deletepamintegration

Deletes the PAM integration from NCM and removes it from PAM if the connection exists

**範例 URL**

```
http://localhost:8060/api/json/pam/delete?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
  "PAM_REMOVED_FROM_NCM_AND_PAM": {
    "statusMsg": "Successfully removed PAM360 configuration",
    "isSuccess": true
  },
  "PAM_REMOVED_FROM_NCM_ONLY": {
    "statusMsg": "Successfully removed PAM360 configuration from Network Configuration Manager. Unable to reach PAM360 service. Kindly remove the configuration in PAM360",
    "isSuccess": true
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="testpamconnectivity"></a>
## Test PAM Connectivity

- **Endpoint**: `test`
- **Method**: `POST`
- **Path**: `/api/json/pam/test`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#testpamconnectivity

Tests the connectivity between NCM and PAM to verify integration settings.

**範例 URL**

```
http://localhost:8060/api/json/pam/test?apiKey=********&test_existing=false&service_name=PAM360&server_name=pam-1234&server_port=8282
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| test_existing | Tests existing PAM configuration if true; otherwise tests new/modified configurations | boolean | - | No |
| service_name | Name of the password manager configured | - | ^(PMP\|PAM360\|CYBERARK)$ | No |
| server_name | Hostname or IP address of the PAM server | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | No |
| server_port | Port number used to connect to the PAM server | - | ^([1-9][0-9]{0,3}\|[1-5][0-9]{4}\|6[0-4][0-9]{3}\|65[0-4][0-9]{2}\|655[0-2][0-9]\|6553[0-5])$ | No |
| auth_token | Authentication token used to authorize requests to the PAM server | - | [p{L}p{N}-_s]+ | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Verification success, Now you can proceed further.","isSuccess":true}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatepamintegrationstatus"></a>
## Update PAM Integration Status

- **Endpoint**: `updatePAMStatus`
- **Method**: `POST`
- **Path**: `/api/json/pam/updatePAMStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#updatepamintegrationstatus

Enables or disables PAM integration in NCM

**範例 URL**

```
http://localhost:8060/api/json/pam/updatePAMStatus?apiKey=********&enabled=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| enabled | Indicates whether PAM integration is enabled | boolean | - | yes |

**範例回應** (HTTP 200)

```json
{
  "PAM360_DISABLED": {
    "statusMsg": "PAM360 has been disabled successfully",
    "isSuccess": true
  },
  "PAM360_ENABLED": {
    "statusMsg": "PAM360 has been enabled successfully",
    "isSuccess": true
  }
}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievepamusers"></a>
## Retrieve PAM Users

- **Endpoint**: `getUsers`
- **Method**: `GET`
- **Path**: `/api/json/pam/getUsers`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievepamusers

Retrieves users associated with device accounts from the PAM system

**範例 URL**

```
http://localhost:8060/api/json/pam/getUsers?apiKey=********&moid=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| moid | The unique identifier of the resource for which user accounts need to be fetched | long | - | No |
| dns_name | Hostname of the resource for which user accounts need to be fetched | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | No |

**範例回應** (HTTP 200)

```json
{"user_names":["test", "test2"],"isSuccess":true}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="schedulepamtasks"></a>
## Schedule PAM Tasks

- **Endpoint**: `schedule`
- **Method**: `POST`
- **Path**: `/api/json/pam/schedule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#schedulepamtasks

Schedules PAM tasks with configurable status, frequency, day, and time.

**範例 URL**

```
http://localhost:8060/api/json/pam/schedule?apiKey=********&admin_status=true&repeat_frequency=daily&day_of_week=0&day_of_month=0&time_hrs=10&time_mins=30&connection_mail_address=test@test.com
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| admin_status | Defines whether the task is enabled (true) or disabled (false) | - | ^(enabled\|disabled)$ | yes |
| repeat_frequency | Specifies the repeat frequency (e.g., daily, weekly, monthly) | - | ^(daily\|weekly\|monthly)$ | No |
| day_of_week | Day of the week for weekly tasks | int | - | No |
| day_of_month | Day of the month for monthly tasks (1-31) | int | - | No |
| time_hrs | Hour of the day (0-23) when the task should occur. | int | - | No |
| time_mins | Minute of the hour (0-59) when the task should occur. | int | - | No |
| connection_mail_address | Email address to notify if the scheduled sync fails | - | ^[%_+a-zA-Z0-9]([a-zA-Z0-9%_-.']*)@([a-zA-Z0-9_-.]*)(.[a-zA-Z]+)$ | No |

**範例回應** (HTTP 200)

```json
{"isSuccess":"true"}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpamtaskdetails"></a>
## Get PAM Task Details

- **Endpoint**: `getSchedule`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSchedule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpamtaskdetails

Retrieves the configured PAM task schedule with status, frequency, day, and time details

**範例 URL**

```
http://localhost:8060/api/json/pam/getSchedule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"connectionFailureMailAddress":"test@test.com","time_hrs":10,"admin_status":"enabled","repeat_frequency":"daily","schedule_name":"CPSyncSchedule","time_mins":0,"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="pamconfigurationstatus"></a>
## PAM Configuration Status

- **Endpoint**: `isPAMConfigured`
- **Method**: `GET`
- **Path**: `/api/json/pam/isPAMConfigured`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#pamconfigurationstatus

Checks whether PAM integration is configured in NCM or not

**範例 URL**

```
http://localhost:8060/api/json/pam/isPAMConfigured?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"redirectURL":"https://PAMServer:8282","isAddOnConfigured":true,"service_name":"PAM360","pamConfigured":true,"pamTokenGenerated":true,"server_url":"https://PAMServer:8282","enabled":true,"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievesyncoperations"></a>
## Retrieve Sync Operations

- **Endpoint**: `getSyncTasks`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSyncTasks`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncoperations

Retrieves the list of manual and scheduled sync operations performed

**範例 URL**

```
http://localhost:8060/api/json/pam/getSyncTasks?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = CPSyncTasks<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = PAMSyncTask__DESCRIPTION<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = PAMSyncTask__DESCRIPTION<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"PAMSyncTask__DESCRIPTION","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: description, Column Index: PAMSyncTask__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: triggered_by, Column Index: PAMSyncTask__USER_NAME, Sortable: Yes, Search: Yes
- Column Value: status, Column Index: PAMSyncTask__STATUS, Sortable: Yes, Search: Yes
- Column Value: start_time, Column Index: PAMSyncTask__START_TIME, Sortable: Yes, Search: No
- Column Value: end_time, Column Index: PAMSyncTask__END_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{"total":1,"records":"2","page":1,"rows":[{"start_time":"Nov 07, 2025 13:05 PM","end_time":"Nov 07, 2025 13:05 PM","description":"Sync operation initiated from application settings.","id":2,"triggered_by":"admin","status":"COMPLETED"},{"start_time":"Nov 07, 2025 12:44 PM","end_time":"Nov 07, 2025 12:44 PM","description":"Sync operation initiated from application settings.","id":1,"triggered_by":"admin","status":"COMPLETED"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievesyncoperationaccounts"></a>
## Retrieve Sync Operation Accounts

- **Endpoint**: `getSyncAccounts`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSyncAccounts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncoperationaccounts

Retrieves the list of accounts synchronized in a specific sync operation.

**範例 URL**

```
http://localhost:8060/api/json/pam/getSyncAccounts?apiKey=********&task_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| task_id | The unique identifier of the sync task to retrieve accounts | long | - | yes |
| jqgrid_id | jqgrid_id = CPSyncAccounts<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = PAMSyncResources__RESOURCE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = PAMSyncResources__RESOURCE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"PAMSyncResources__RESOURCE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: resource_name, Column Index: PAMSyncResources__RESOURCE_NAME, Sortable: Yes, Search: Yes
- Column Value: account_name, Column Index: PAMSyncAccounts__ACCOUNT_NAME, Sortable: Yes, Search: Yes
- Column Value: op_type, Column Index: PAMSyncAccounts__OP_TYPE, Sortable: Yes, Search: Yes
- Column Value: updated_time, Column Index: PAMSyncAccounts__UPDATED_TIME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"updated_time":"Nov 07, 2025 13:05 PM","account_name":"test","task_id":2,"id":1,"op_type":"ADD","resource_name":"10.5.X.X"}]}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievesyncedresources"></a>
## Retrieve Synced Resources

- **Endpoint**: `getSharedResources`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSharedResources`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncedresources

Retrieves all resources synchronized with PAM, including the number of accounts per resource

**範例 URL**

```
http://localhost:8060/api/json/pam/getSharedResources?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = CPSharedResources<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = PAMResources__RESOURCE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = PAMResources__RESOURCE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"PAMResources__RESOURCE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: resource_name, Column Index: PAMResources__RESOURCE_NAME, Sortable: Yes, Search: Yes
- Column Value: resource_type, Column Index: PAMResources__RESOURCE_TYPE, Sortable: Yes, Search: Yes
- Column Value: number_of_accounts, Column Index: PAMResources__NO_OF_ACCOUNTS, Sortable: Yes, Search: Yes
- Column Value: last_updated_time, Column Index: PAMResources__LAST_UPDATED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"last_updated_time":"Nov 07, 2025 13:05 PM","resource_type":"Cisco IOS","number_of_accounts":1,"id":1,"resource_name":"10.5.X.X"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievesharedaccountsforresource"></a>
## Retrieve Shared Accounts for Resource

- **Endpoint**: `getSharedAccounts`
- **Method**: `GET`
- **Path**: `/api/json/pam/getSharedAccounts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesharedaccountsforresource

Retrieves the list of accounts shared from PAM for a specific resource

**範例 URL**

```
http://localhost:8060/api/json/pam/getSharedAccounts?apiKey=********&resource_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resource_id | The unique identifier of the resource for which shared accounts are retrieved | long | - | yes |
| jqgrid_id | jqgrid_id = CPSharedAccounts<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = PAMAccounts__ACCOUNT_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = PAMAccounts__ACCOUNT_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"PAMAccounts__ACCOUNT_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: account_name, Column Index: PAMAccounts__ACCOUNT_NAME, Sortable: Yes, Search: Yes
- Column Value: favourite, Column Index: PAMAccounts__IS_FAVOURITE, Sortable: Yes, Search: Yes
- Column Value: module, Column Index: PAMAccountsMapping__MODULE_NAME, Sortable: Yes, Search: Yes
- Column Value: updated_time, Column Index: PAMAccountsMapping__LAST_ACCESSED_TIME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"updated_time":"Nov 07, 2025 13:05 PM","account_id":"1","account_name":"test","module":"NCM","resource_id":1,"id":1,"favourite":false}]}
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
