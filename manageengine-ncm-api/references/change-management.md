# NCM REST API — Change Management

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html （17 個 API）

## 目錄

- [Get Change Management Template Details](#getchangemanagementtemplatedetails) — `GET /api/json/ncmchange/getNotificationActionDetails`
- [List All Change Management Template](#listallchangemanagementtemplate) — `GET /api/json/ncmchange/getNotificationActionList`
- [Add BackUp Change Management Profile](#addbackupchangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add Configlets Change Management Profile](#addconfigletschangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add Compliance Change Management Profile](#addcompliancechangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add FirmwareVulnerability Change Management Profile](#addfirmwarevulnerabilitychangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add ConfigChange Change Management Profile](#addconfigchangechangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add Startup Conflict Change Management Profile](#addstartupconflictchangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add BaseLine Conflict Change Management Profile](#addbaselineconflictchangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add Approval Request Change Management Profile](#addapprovalrequestchangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Add EOL EOS Change Management Profile](#addeoleoschangemanagementprofile) — `POST /api/json/ncmchange/addNotificationRule`
- [Delete Change Management Profile](#deletechangemanagementprofile) — `POST /api/json/ncmchange/deleteNotificationRule`
- [Get Change management Profile Details](#getchangemanagementprofiledetails) — `GET /api/json/ncmchange/getNotificationRuleDetails`
- [Get Change Management Profile List](#getchangemanagementprofilelist) — `GET /api/json/ncmchange/getNotificationRuleList`
- [Toggle Change Management Profile](#togglechangemanagementprofile) — `POST /api/json/ncmchange/toggleNotificationRuleStatus`
- [Delete Change Management Template](#deletechangemanagementtemplate) — `POST /api/json/ncmchange/deleteNotificationAction`
- [Get Change Management Audit Report](#getchangemanagementauditreport) — `GET /api/json/ncmchange/getNotificationRuleAudit`

<a id="getchangemanagementtemplatedetails"></a>
## Get Change Management Template Details

- **Endpoint**: `getNotificationActionDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmchange/getNotificationActionDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementtemplatedetails

Retrieves the Change Management template form data for create and edit flows, including pre-render data and the event type of the specified template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/getNotificationActionDetails?apiKey=********&actionId=4
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| actionId | Use this parameter to retrieve the template details. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "preRender": {
        "typeVariables": {
            "BACKUP": {
                "Invoked By": "$backup_invokedby"
            },
            "FIRMWARE_VULNERABILITY": {
                "Published Date": "$fwv_published",
                "Vulnerability Type": "$fwv_vulnerability_type",
                "Base Score": "$fwv_basescore",
                "CVE ID": "$fwv_cveid",
                "Summary": "$fwv_summary",
                "Reference URL": "$fwv_reference_urls",
                "Severity": "$fwv_severity",
                "Last Updated Date": "$fwv_last_updated"
            },
            "STARTUP_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "BASELINE_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "EOL_EOS": {
                "Managed Status": "$managed",
                "SysLog Status": "$syslog_status",
                "Startup Conflict": "$startup_conflict",
                "Message": "$message",
                "System Location": "$system_location",
                "Profile": "$profile_name",
                "Template": "$template_name",
                "OS Type": "$os_type",
                "Serial Number": "$serial_number",
                "Credential Status": "$cred_validity",
                "OS Version": "$os_version",
                "IP Address": "$ipaddress",
                "End Of Support Date": "$end_of_support",
                "End Of Sale Date": "$end_of_sale",
                "System Contact": "$system_contact",
                "Last Operation Status": "$last_operation_status",
                "Device Template": "$device_template",
                "Compliance Status": "$compliance_status",
                "Custom Column 2": "$custom_column2",
                "Custom Column 1": "$custom_column1",
                "Device Type": "$device_type",
                "Custom Column 3": "$custom_column3",
                "Vendor": "$system_vendor",
                "Host Name": "$host_name",
                "System Description": "$system_desc",
                "MAC Address": "$mac_address",
                "Backup Status": "$backup_status",
                "Series": "$series",
                "Last Backup At": "$last_backup",
                "Baseline Running Conflict": "$baseline_conflict",
                "Model": "$model",
                "Profile Trigger Time": "$ruleTriggerTime"
            },
... (截斷，完整共 191 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallchangemanagementtemplate"></a>
## List All Change Management Template

- **Endpoint**: `getNotificationActionList`
- **Method**: `GET`
- **Path**: `/api/json/ncmchange/getNotificationActionList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#listallchangemanagementtemplate

Provides a list of all configured Change Management notification actions list

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/getNotificationActionList?apiKey=********&filter=BACKUP
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| filter | Use this parameter to filter templates based on the event type. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS\|BACKUP\|CONFIGLETS\|STARTUP_CONFLICT\|BASELINE_CONFLICT)$ | No |
| jqgrid_id | jqgrid_id = notificationActions<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NotificationProfile__PROFILENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NotificationProfile__PROFILENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NotificationProfile__PROFILENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: actionName, Column Index: NotificationProfile__PROFILENAME, Sortable: Yes, Search: Yes
- Column Value: type, Column Index: NotificationProfile__ACTIONNAME, Sortable: Yes, Search: Yes
- Column Value: eventType, Column Index: NCMNotificationActionToEventTypeMapping__EVENT_TYPE, Sortable: Yes, Search: Yes
- Column Value: createdByName, Column Index: AaaLogin__NAME, Sortable: Yes, Search: Yes
- Column Value: Actions, Column Index: Actions, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "createdByName": "admin",
            "isEditable": true,
            "createdBy": 1,
            "actionId": 1,
            "eventType": "Config Change",
            "id": 1,
            "type": "Send Email",
            "actionName": "Test_SEND_EMAIL_Migrate"
        },
        {
            "createdByName": "admin",
            "isEditable": true,
            "createdBy": 1,
            "actionId": 2,
            "eventType": "Config Change",
            "id": 2,
            "type": "NCMRollback",
            "actionName": "da_ROLLBACK_CONFIG_Migrate"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addbackupchangemanagementprofile"></a>
## Add BackUp Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addbackupchangemanagementprofile

Adds a new Change Management profile for the Backup event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addconfigletschangemanagementprofile"></a>
## Add Configlets Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addconfigletschangemanagementprofile

Adds a new Change Management profile for the Configlets event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addcompliancechangemanagementprofile"></a>
## Add Compliance Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addcompliancechangemanagementprofile

Adds a new Change Management profile for the Compliance event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addfirmwarevulnerabilitychangemanagementprofile"></a>
## Add FirmwareVulnerability Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addfirmwarevulnerabilitychangemanagementprofile

Adds a new Change Management profile for the Firmware Vulnerability event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addconfigchangechangemanagementprofile"></a>
## Add ConfigChange Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addconfigchangechangemanagementprofile

Adds a new Change Management profile for the Configuration Change event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addstartupconflictchangemanagementprofile"></a>
## Add Startup Conflict Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addstartupconflictchangemanagementprofile

Adds a new Change Management profile for the Startup Conflict event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addbaselineconflictchangemanagementprofile"></a>
## Add BaseLine Conflict Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addbaselineconflictchangemanagementprofile

Adds a new Change Management profile for the Baseline Conflict event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addapprovalrequestchangemanagementprofile"></a>
## Add Approval Request Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addapprovalrequestchangemanagementprofile

Adds a new Change Management profile for the Approval Request event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addeoleoschangemanagementprofile"></a>
## Add EOL EOS Change Management Profile

- **Endpoint**: `addNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/addNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addeoleoschangemanagementprofile

Adds a new Change Management profile for the EOL/EOS event type with the specified configuration, filter criteria, and associated template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| triggers | Specifies the event triggers that determine when the Change Management Profile should be executed. | JSONObject | - | yes |
| eventType | Specifies the event type for which the Change Management profile should be triggered. | - | ^(COMPLIANCE\|FIRMWARE_VULNERABILITY\|CONFIG_CHANGE\|APPROVAL_REQUEST\|EOL_EOS)$ | yes |
| isEdit | Specifies whether the Change Management profile is being updated (true) or newly created (false). | boolean | - | No |
| ruleId | Specifies the ID of the existing Change Management profile to be updated. | long | - | No |
| ruleName | Specifies the name of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!+:@#$s-_\/',])+$ | No |
| description | Specifies the description of the Change Management profile. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| filter_type | Specifies the filter type used to select devices or device groups for the Change Management profile. | - | ^(device\|device_group)$ | yes |
| filter_id | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. | long | - | No |
| selected_ids | Selected resources or device groups | JSONArray | - | No |
| actionIds | Specifies the list of template IDs to be associated with the Change Management profile. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletechangemanagementprofile"></a>
## Delete Change Management Profile

- **Endpoint**: `deleteNotificationRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/deleteNotificationRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementprofile

Deletes the specified Change Management profile.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/deleteNotificationRule?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ruleIds | Specifies the list of rule IDs to be deleted from the Change Management profile. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getchangemanagementprofiledetails"></a>
## Get Change management Profile Details

- **Endpoint**: `getNotificationRuleDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmchange/getNotificationRuleDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementprofiledetails

Retrieves the details of the specified Change Management profile, including its configuration, event types, associated device details, and associated templates.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/getNotificationRuleDetails?apiKey=********&ruleId=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ruleId | Specifies the ID of the Change Management Profile to retrieve its details. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "createdByName": "system",
    "preRender": {
        "typeVariables": {
            "BACKUP": {
                "Invoked By": "$backup_invokedby"
            },
            "FIRMWARE_VULNERABILITY": {
                "Published Date": "$fwv_published",
                "Vulnerability Type": "$fwv_vulnerability_type",
                "Base Score": "$fwv_basescore",
                "CVE ID": "$fwv_cveid",
                "Summary": "$fwv_summary",
                "Reference URL": "$fwv_reference_urls",
                "Severity": "$fwv_severity",
                "Last Updated Date": "$fwv_last_updated"
            },
            "STARTUP_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "BASELINE_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "EOL_EOS": {
                "Managed Status": "$managed",
                "SysLog Status": "$syslog_status",
                "Startup Conflict": "$startup_conflict",
                "Message": "$message",
                "System Location": "$system_location",
                "Profile": "$profile_name",
                "Template": "$template_name",
                "OS Type": "$os_type",
                "Serial Number": "$serial_number",
                "Credential Status": "$cred_validity",
                "OS Version": "$os_version",
                "IP Address": "$ipaddress",
                "End Of Support Date": "$end_of_support",
                "End Of Sale Date": "$end_of_sale",
                "System Contact": "$system_contact",
                "Last Operation Status": "$last_operation_status",
                "Device Template": "$device_template",
                "Compliance Status": "$compliance_status",
                "Custom Column 2": "$custom_column2",
                "Custom Column 1": "$custom_column1",
                "Device Type": "$device_type",
                "Custom Column 3": "$custom_column3",
                "Vendor": "$system_vendor",
                "Host Name": "$host_name",
                "System Description": "$system_desc",
                "MAC Address": "$mac_address",
                "Backup Status": "$backup_status",
                "Series": "$series",
                "Last Backup At": "$last_backup",
                "Baseline Running Conflict": "$baseline_conflict",
                "Model": "$model",
                "Profile Trigger Time": "$ruleTriggerTime"
... (截斷，完整共 207 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getchangemanagementprofilelist"></a>
## Get Change Management Profile List

- **Endpoint**: `getNotificationRuleList`
- **Method**: `GET`
- **Path**: `/api/json/ncmchange/getNotificationRuleList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementprofilelist

Retrieves a list of all configured Change Management profiles.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/getNotificationRuleList?apiKey=********&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Specifies the device group ID to retrieve the list of Change Management Profile associated with the specified device group. | long | - | No |
| RESOURCEID | Specifies the device resource ID to retrieve the list of Change Management Profile associated with the specified device. | long | - | No |
| jqgrid_id | jqgrid_id = deviceDGNotificationRules,notificationRules<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMNotificationProfile__PROFILE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMNotificationProfile__PROFILE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMNotificationProfile__PROFILE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: ruleName, Column Index: NCMNotificationProfile__PROFILE_NAME, Sortable: Yes, Search: Yes
- Column Value: description, Column Index: NCMNotificationProfile__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: eventType, Column Index: NCMNotificationProfile__EVENT_TYPE, Sortable: Yes, Search: Yes
- Column Value: status, Column Index: NCMNotificationProfile__STATUS, Sortable: Yes, Search: Yes
- Column Value: createdByName, Column Index: NCMNotificationProfile__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: tagName, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: lastModifiedBy, Column Index: NCMNotificationProfile__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "createdByName": "admin",
            "isEditable": true,
            "createdBy": 1,
            "lastModifiedBy": "admin",
            "ruleName": "Backup",
            "eventType": "Backup",
            "id": 301,
            "tagName": "",
            "ruleId": 301,
            "status": true
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="togglechangemanagementprofile"></a>
## Toggle Change Management Profile

- **Endpoint**: `toggleNotificationRuleStatus`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/toggleNotificationRuleStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#togglechangemanagementprofile

Enables or disables the specified Change Management profile.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/toggleNotificationRuleStatus?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ruleId | Specifies the ID of the Change Management Profile whose status needs to be enabled or disabled. | long | - | yes |
| status | Specifies the status to be set for the Change Management Profile (Enable/Disable). | boolean | - | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Status updated successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletechangemanagementtemplate"></a>
## Delete Change Management Template

- **Endpoint**: `deleteNotificationAction`
- **Method**: `POST`
- **Path**: `/api/json/ncmchange/deleteNotificationAction`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementtemplate

Deletes the specified Change Management template.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/deleteNotificationAction?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| actionIds | Specifies the list of change management template IDs to be deleted. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Template(s) deleted successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getchangemanagementauditreport"></a>
## Get Change Management Audit Report

- **Endpoint**: `getNotificationRuleAudit`
- **Method**: `GET`
- **Path**: `/api/json/ncmchange/getNotificationRuleAudit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementauditreport

Retrieves the Change Management audit report, including details of profile executions.

**範例 URL**

```
http://localhost:8060/api/json/ncmchange/getNotificationRuleAudit?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = NCM_NotificationProfilesRuleAudit<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMResource__ADDRESS<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMResource__ADDRESS<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMResource__ADDRESS","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: IP_ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: ProfileName, Column Index: NCMNotificationRuleAudit__PROFILE_NAME, Sortable: Yes, Search: Yes
- Column Value: EventType, Column Index: NCMNotificationRuleAudit__EVENT_TYPE, Sortable: Yes, Search: Yes
- Column Value: TemplateName, Column Index: NCMNotificationRuleAudit__ACTION_TYPE, Sortable: Yes, Search: Yes
- Column Value: AuditTime, Column Index: NCMNotificationRuleAudit__AUDIT_TIME, Sortable: Yes, Search: No
- Column Value: ExecutionStatus, Column Index: NCMNotificationRuleAudit__EXECUTION_STATUS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "-1",
    "rows": [
        {
            "EventType": "COMPLIANCE",
            "ExecutionStatus": "Success",
            "AuditTime": "Oct 29, 2026 05:03 PM",
            "TemplateName": "SERVICEDESK",
            "ProfileName": "Compliance_profile",
            "IP_ADDRESS": "10.5.X.X"
        },
        {
            "EventType": "COMPLIANCE",
            "ExecutionStatus": "Success",
            "AuditTime": "Oct 29, 2026 05:03 PM",
            "TemplateName": "NCM_EmailBasedSMS",
            "ProfileName": "Compliance_profile",
            "IP_ADDRESS": "10.5.X.X"
        },
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
