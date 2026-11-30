# NCM REST API — Tags

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html （20 個 API）

## 目錄

- [Get All Credential Rules](#getallcredentialrules) — `GET /api/json/ncmtags/getAllCredentialRules`
- [Render Credentials Rule](#rendercredentialsrule) — `GET /api/json/ncmtags/renderCredentialsRule`
- [Get Credential Rule Audit](#getcredentialruleaudit) — `GET /api/json/ncmtags/getCrRuleAudit`
- [Delete Credential Rule Audit](#deletecredentialruleaudit) — `POST /api/json/ncmtags/deleteCrRuleAudit`
- [Get Tag Details](#gettagdetails) — `GET /api/json/ncmtags/tagPreRenders`
- [Retrieve Tags Details](#retrievetagsdetails) — `GET /api/json/ncmtags/tagsList`
- [List All Tags](#listalltags) — `GET /api/json/ncmtags/listAllTags`
- [Update Tag Custom Columns](#updatetagcustomcolumns) — `POST /api/json/ncmtags/updateTagCustomColumnDetails`
- [List Tag Devices](#listtagdevices) — `GET /api/json/ncmtags/listTagDevices`
- [List Tag Configlets](#listtagconfiglets) — `GET /api/json/ncmtags/listTagConfiglets`
- [List Tag Schedules](#listtagschedules) — `GET /api/json/ncmtags/listTagSchedules`
- [List Tag Policies](#listtagpolicies) — `GET /api/json/ncmtags/listTagPolicies`
- [List Tag Device Groups](#listtagdevicegroups) — `GET /api/json/ncmtags/listTagDGs`
- [List Tag Notifications](#listtagnotifications) — `GET /api/json/ncmtags/listTagNotifications`
- [List Tag Credentials](#listtagcredentials) — `GET /api/json/ncmtags/listTagCredentials`
- [List Tag SSH Keys](#listtagsshkeys) — `GET /api/json/ncmtags/listTagSSHKeys`
- [List Tag Users](#listtagusers) — `GET /api/json/ncmtags/listTagUsers`
- [Get Tag Custom Columns](#gettagcustomcolumns) — `GET /api/json/ncmtags/getTagCustomColumnDetails`
- [Associate Tag to Resource](#associatetagtoresource) — `POST /api/json/ncmtags/associateTagtoResource`
- [Retrieve Tag Name](#retrievetagname) — `GET /api/json/ncmtags/getTagName`

<a id="getallcredentialrules"></a>
## Get All Credential Rules

- **Endpoint**: `getAllCredentialRules`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/getAllCredentialRules`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#getallcredentialrules

Retrieves a paginated list of Credential Rules available in NCM. This endpoint is typically used to populate a grid or table view in the UI. The response includes both the Credential Rule data and pagination metadata.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/getAllCredentialRules?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "headers": [
        {
            "hidden": true,
            "displayName": "",
            "name": "id"
        },
        {
            "displayName": "webclient.ncm.credRule.ruleOrder",
            "name": "RULE_ORDER",
            "width": "5"
        },
        {
            "formatter": "cellValueEscapeFormat",
            "displayName": "webclient.admin.alarmesc.RuleName",
            "classes": "pointer",
            "name": "RULENAME",
            "width": "15"
        },
        {
            "formatter": "formatCredRuleCriteria",
            "displayName": "webclient.opm.group.create.step2",
            "classes": "pointer",
            "name": "CRITERIA",
            "width": "50"
        },
        {
            "hidden": true,
            "displayName": "",
            "classes": "pointer",
            "name": "DEVICE_CRI_TYPE"
        },
        {
            "hidden": true,
            "displayName": "",
            "name": "STATUS"
        },
        {
            "displayName": "opu.common.PROTOCOL",
            "classes": "pointer",
            "name": "PROTOCOL_NAME",
            "width": "10"
        },
        {
            "formatter": "cellValueEscapeFormat",
            "displayName": "ncm.acd.Profile_Name",
            "classes": "pointer",
            "name": "PROFILENAME",
            "width": "10"
        },
        {
            "formatter": "formatCredRuleAction",
            "displayName": "webclient.action.actions",
            "classes": "pointer",
            "name": "ACTION",
            "width": "10"
        }
    ],
    "colCount": 6,
    "gridId": "CredentialRules",
... (截斷，完整共 92 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="rendercredentialsrule"></a>
## Render Credentials Rule

- **Endpoint**: `renderCredentialsRule`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/renderCredentialsRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#rendercredentialsrule

Retrieves detailed information for a specific credential rule, including its associated credential profiles and rule criteria.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/renderCredentialsRule?apiKey=********&RULEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULEID | Unique identifier of the credential rule whose details are to be retrieved.<br>You can use the getAllCredentialRules API to obtain the corresponding RULEID. | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "UnselectedDGMap": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "3": "CiscoSwitch Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group"
    },
    "LoginId": 1,
    "DG_DESCRIPTION": {
        "1": "ncm.default_devicegroup.description",
        "2": "ncm.ciscorouter_group.description",
        "3": "ncm.ciscoswitch_group.description",
        "4": "ncm.bkupfailure_group.description",
        "5": "ncm.devicegroup.cisco.ios.desc",
        "6": "ncm.devicegroup.cisco.asa.desc"
    },
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "3": "CiscoSwitch Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group"
    },
    "profiles": [
        {
            "PROFILENAME": "test",
            "PROFILEID": 301
        }
    ],
    "protocols": [
        {
            "COMBINATIONID": 1,
            "DISPLAYNAME": "SSH"
        },
        {
            "COMBINATIONID": 2,
            "DISPLAYNAME": "SSH - SCP"
        },
        {
            "COMBINATIONID": 3,
            "DISPLAYNAME": "SSH - TFTP"
        },
        {
            "COMBINATIONID": 7,
            "DISPLAYNAME": "SSH - SFTP"
        },
        {
            "COMBINATIONID": 4,
            "DISPLAYNAME": "TELNET"
        },
        {
            "COMBINATIONID": 5,
            "DISPLAYNAME": "TELNET - TFTP"
        },
        {
            "COMBINATIONID": 6,
... (截斷，完整共 67 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcredentialruleaudit"></a>
## Get Credential Rule Audit

- **Endpoint**: `getCrRuleAudit`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/getCrRuleAudit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#getcredentialruleaudit

Retrieves a paginated list of audit records for a specified credential rule. These audits help identify which credential rules have been applied to which devices. The response includes pagination metadata as well.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/getCrRuleAudit?apiKey=********&ruleId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ruleId | Unique identifier of the credential rule whose details are to be retrieved.<br>You can use the getAllCredentialRules API to obtain the corresponding RULEID. | long | - | No |
| jqgrid_id | jqgrid_id = CredRuleAudit<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCrRuleAudit__RULENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCrRuleAudit__RULENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCrRuleAudit__RULENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: RULENAME, Column Index: NCMCrRuleAudit__RULENAME, Sortable: Yes, Search: Yes
- Column Value: RESOURCENAME, Column Index: NCMCrRuleAudit__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: PROFILENAME, Column Index: NCMCrRuleAudit__PROFILENAME, Sortable: Yes, Search: Yes
- Column Value: INVOKED_BY, Column Index: NCMCrRuleAudit__INVOKED_BY, Sortable: Yes, Search: Yes
- Column Value: TIMESTAMP, Column Index: NCMCrRuleAudit__TIMESTAMP, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "-1",
    "page": 1,
    "rows": [
        {
            "PROFILENAME": "test",
            "RULENAME": "Cred Rule Test",
            "TIMESTAMP": "Nov 11, 2025 15:54 PM",
            "RESOURCENAME": "172.21.0.251",
            "RULEID": 1,
            "id": 1,
            "INVOKED_BY": "admin"
        },
        {
            "PROFILENAME": "test",
            "RULENAME": "Cred Rule Test",
            "TIMESTAMP": "Nov 11, 2025 15:54 PM",
            "RESOURCENAME": "172.21.0.241",
            "RULEID": 1,
            "id": 2,
            "INVOKED_BY": "admin"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletecredentialruleaudit"></a>
## Delete Credential Rule Audit

- **Endpoint**: `deleteCrRuleAudit`
- **Method**: `POST`
- **Path**: `/api/json/ncmtags/deleteCrRuleAudit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#deletecredentialruleaudit

This API is used to delete the specified credential rule audit records.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/deleteCrRuleAudit?apiKey=********&AUDIT_IDS=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| AUDIT_IDS | Array of unique identifiers of the credential rule audit records that are being deleted.<br>You can use the getCrRuleAudit API to obtain the AUDIT ID. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Audit record(s) removed successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="gettagdetails"></a>
## Get Tag Details

- **Endpoint**: `tagPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/tagPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagdetails

Retrieves detailed information of a tag, including their names, display names, tagID, descriptions, and associated custom column values.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/tagPreRenders?apiKey=********&TAG_ID=501
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | Unique identifier for the tag for which details need to be fetched | long | - | No |

**範例回應** (HTTP 200)

```json
{"tagDisplayName":"Chennai","customColName1":"Custom Column 1","TAG_NAMES":["Chennai"],"Description":"Chennai specific objects","tagId":"1","availableProbeList":[],"tagName":"TestTag","TAG_DISPLAYNAMES":["Chennai"],"customColVal1":"","customColName3":"Custom Column 3","customColName2":"Custom Column 2","customColVal3":"","customColVal2":""}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievetagsdetails"></a>
## Retrieve Tags Details

- **Endpoint**: `tagsList`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/tagsList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagsdetails

Retrieves detailed information of all tags, including their names, tagID, display names and associated custom column values.

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/tagsList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"customColName1":"Country","customColName3":"City","tags":[{"TagName":"Chennai","TagId":2701,"DisplayName":"Chennai"}],"customColName2":"Location"}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listalltags"></a>
## List All Tags

- **Endpoint**: `listAllTags`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listAllTags`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listalltags

Retrieves a list of all tags configured, including their names, display names and associated custom column details

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listAllTags?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DETagsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMTag__TAGNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMTag__TAGNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMTag__TAGNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: TAGNAME, Column Index: NCMTag__TAGNAME, Sortable: Yes, Search: Yes
- Column Value: DISPLAYNAME, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: COLUMNVALUE1, Column Index: NCMTagCustomColumn__COLUMNVALUE1, Sortable: Yes, Search: Yes
- Column Value: COLUMNVALUE2, Column Index: NCMTagCustomColumn__COLUMNVALUE2, Sortable: Yes, Search: Yes
- Column Value: COLUMNVALUE3, Column Index: NCMTagCustomColumn__COLUMNVALUE3, Sortable: Yes, Search: Yes
- Column Value: action, Column Index: action, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"DISPLAYNAME":"Chennai","TAGNAME":"Chennai","COLUMNVALUE1":"","COLUMNVALUE2":"","COLUMNVALUE3":"","id":1}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatetagcustomcolumns"></a>
## Update Tag Custom Columns

- **Endpoint**: `updateTagCustomColumnDetails`
- **Method**: `POST`
- **Path**: `/api/json/ncmtags/updateTagCustomColumnDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#updatetagcustomcolumns

Updates the default custom column details of a tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/updateTagCustomColumnDetails?apiKey=********&customColName1=Location&customColName2=Contact%20Person&customColName3=Address
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| customColName1 | Custom column value1 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| customColName2 | Custom column value2 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| customColName3 | Custom column value3 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Custom column names are updated for tags successfully!","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagdevices"></a>
## List Tag Devices

- **Endpoint**: `listTagDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagdevices

Retrieves a list of devices associated with a specific tag, allowing administrators to see which devices are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagDevices?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated devices need to be fetched. | long | - | yes |
| jqgrid_id | jqgrid_id = DETagDevicesList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMResource__RESOURCENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMResource__RESOURCENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMResource__RESOURCENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IP_ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: DEVICE_TYPE, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: LAST_OPERATIONSTATUS, Column Index: NCMOperationStateHolder__OPERATIONSTATUS, Sortable: Yes, Search: No
- Column Value: STARTUP_CONFLICT, Column Index: NCMResourcesConfConflict__ISCONFLICT, Sortable: Yes, Search: No
- Column Value: COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: Yes, Search: No
- Column Value: BASELINE_CONFLICT, Column Index: NCMBaseRunningConflict__ISCONFLICT, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"DEVICE_TYPE":"Cisco Router","SERIES":"C2951","STARTUP_CONFLICT":true,"BASELINE_CONFLICT":true,"OPERATIONSTATUS":"SUCCESS","COMPLIANCE_STATUS":"Violation","RESOURCENAME":"10.5.X.X","OPERATIONTYPE":"Backup","IP_ADDRESS":"10.5.X.X","id":901,"MODEL":"CISCO2951/K9"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagconfiglets"></a>
## List Tag Configlets

- **Endpoint**: `listTagConfiglets`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagconfiglets

Retrieves a list of configuration templates (configlets) associated with a specific tag, allowing administrators see which configlets are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagConfiglets?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated configlets need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagConfigletsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMTemplate__TEMPLATE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMTemplate__TEMPLATE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMTemplate__TEMPLATE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: TEMPLATE_NAME, Column Index: NCMTemplate__TEMPLATE_NAME, Sortable: Yes, Search: Yes
- Column Value: OWNER_NAME, Column Index: NCMTemplate__OWNER_NAME, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_TIME, Column Index: NCMTemplate__LAST_MODIFIED_TIME, Sortable: Yes, Search: Yes
- Column Value: TEMPLATE_TYPE, Column Index: NCMTemplate__TEMPLATE_TYPE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"2","page":1,"rows":[{"TEMPLATE_NAME":".TagAdmin123","LAST_MODIFIED_TIME":"Nov 11, 2025 15:15 PM","OWNER_NAME":"TagAdmin","TEMPLATE_TYPE":"COMMAND_LINE_MODE","id":31501}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagschedules"></a>
## List Tag Schedules

- **Endpoint**: `listTagSchedules`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagSchedules`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagschedules

Retrieves a list of schedules associated with a specific tag, showing which scheduled tasks or jobs are under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagSchedules?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated schedules need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagSchedulesList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = Schedule__SCHEDULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = Schedule__SCHEDULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"Schedule__SCHEDULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: SCHEDULE_NAME, Column Index: Schedule__SCHEDULE_NAME, Sortable: Yes, Search: Yes
- Column Value: TASK_TYPE, Column Index: NCMSchedule__TASK_TYPE, Sortable: Yes, Search: Yes
- Column Value: ADMIN_STATUS, Column Index: Scheduled_Task__ADMIN_STATUS, Sortable: Yes, Search: No
- Column Value: LoginNAME, Column Index: AaaLogin__NAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"LoginNAME":"TagAdmin","ADMIN_STATUS":3,"TASK_TYPE":"Configuration Backup","id":39304,"SCHEDULE_NAME":"TestSchedule"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagpolicies"></a>
## List Tag Policies

- **Endpoint**: `listTagPolicies`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagPolicies`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagpolicies

Retrieves a list of compliance policies associated with a specific tag, allowing administrators to see which compliance policies are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagPolicies?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated compliance policies need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagPoliciesList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCOMPLIANCEPOLICY__COMPPOLICY_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCOMPLIANCEPOLICY__COMPPOLICY_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCOMPLIANCEPOLICY__COMPPOLICY_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: POLICY_NAME, Column Index: NCMCOMPLIANCEPOLICY__COMPPOLICY_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMCOMPLIANCEPOLICY__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: CONFIG_TYPE, Column Index: NCMCOMPLIANCEPOLICY__CONFIG_TYPE, Sortable: Yes, Search: Yes
- Column Value: CREATED_BY, Column Index: NCMCOMPLIANCEPOLICY__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_BY, Column Index: NCMCOMPLIANCEPOLICY__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"POLICY_NAME":"TagPolicy","CREATED_BY":"TagAdmin","LAST_MODIFIED_BY":"TagAdmin","DESCRIPTION":"","CONFIG_TYPE":"Running","id":19801}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagdevicegroups"></a>
## List Tag Device Groups

- **Endpoint**: `listTagDGs`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagDGs`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagdevicegroups

Retrieves a list of device groups (DGs) associated with a specific tag, showing which device groups include under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagDGs?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated device groups need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagDGsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMDeviceGroup__DEVICE_GROUP_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMDeviceGroup__DEVICE_GROUP_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMDeviceGroup__DEVICE_GROUP_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DEVICE_GROUP_NAME, Column Index: NCMDeviceGroup__DEVICE_GROUP_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMDeviceGroup__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"ComplianceStatus2":0,"ComplianceStatus1":0,"ConflictStatus":1,"ConflictStatus2":0,"DESCRIPTION":"","ComplianceStatus":1,"ConflictStatus1":0,"id":16804,"DEVICE_GROUP_NAME":"TagPublicGroup","IsGlobal":false}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagnotifications"></a>
## List Tag Notifications

- **Endpoint**: `listTagNotifications`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagNotifications`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagnotifications

Retrieves a list of change notifications associated with a specific tag, showing which change notifications are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagNotifications?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated notifications need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagNotificationList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: PROFILE_NAME, Column Index: NCMNotificationProfile__PROFILE_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMNotificationProfile__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: EVENT_TYPE, Column Index: NCMNotificationProfile__EVENT_TYPE, Sortable: Yes, Search: Yes
- Column Value: ACTIONNAME, Column Index: NotificationProfile__ACTIONNAME, Sortable: Yes, Search: Yes
- Column Value: CREATED_BY, Column Index: NCMNotificationProfile__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_BY, Column Index: NCMNotificationProfile__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"CREATED_BY":"TagAdmin","ACTIONS_DISPLAY_NAME":"Rollback Config","LAST_MODIFIED_BY":"TagAdmin","DESCRIPTION":"","RULE_NAME":"TagNotification","id":10801,"CHANGETYPE_DISPLAY_NAME":"Authorized or Unauthorized change","CONDITION_DISPLAY_NAME":"Any configuration changed"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagcredentials"></a>
## List Tag Credentials

- **Endpoint**: `listTagCredentials`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagCredentials`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagcredentials

Retrieves a list of credentials associated with a specific tag, showing which device credentials are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagCredentials?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated credentials need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagCredentialsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMSharedProfile__PROFILENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMSharedProfile__PROFILENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMSharedProfile__PROFILENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: PROFILENAME, Column Index: NCMSharedProfile__PROFILENAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMSharedProfile__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"id":12,"PROFILENAME":"TagSSHCredential","DESCRIPTION":"Test Backup Credentials"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagsshkeys"></a>
## List Tag SSH Keys

- **Endpoint**: `listTagSSHKeys`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagSSHKeys`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagsshkeys

Retrieves a list of SSH keys associated with a specific tag, showing which SSH keys are categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagSSHKeys?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated SSH keys need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagSSHKeyList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMSSHPrivPubKeys__KEYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMSSHPrivPubKeys__KEYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMSSHPrivPubKeys__KEYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: KEYNAME, Column Index: NCMSSHPrivPubKeys__KEYNAME, Sortable: Yes, Search: Yes
- Column Value: COMMENTS, Column Index: NCMSSHPrivPubKeys__COMMENTS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"total":1,"records":"1","page":1,"rows":[{"id":12,"KEYNAME":"TagSSHKey","COMMENTS":"New SSH Key"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listtagusers"></a>
## List Tag Users

- **Endpoint**: `listTagUsers`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/listTagUsers`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagusers

Retrieves a list of users associated with a specific tag, showing which users have categorized under that tag

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/listTagUsers?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose associated users need to be fetched | long | - | yes |
| jqgrid_id | jqgrid_id = DETagUsersList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = AAAUSER__FIRST_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = AAAUSER__FIRST_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"AAAUSER__FIRST_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: FIRST_NAME, Column Index: AAAUSER__FIRST_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: AAAUSER__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: AUTHENTICATION, Column Index: AUTHENTICATION, Sortable: Yes, Search: No
- Column Value: CURRENT_LOGIN, Column Index: CURRENT_LOGIN, Sortable: Yes, Search: No
- Column Value: PREVIOUS_LOGIN, Column Index: PREVIOUS_LOGIN, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{"page":1,"rows":[{"AUTHENTICATION":"Local Authentication","CURRENT_LOGIN":"13 Nov 2025 03:09:54 PM IST","PREVIOUS_LOGIN":"11 Nov 2025 03:26:27 PM IST","DESCRIPTION":"Administrator","id":405,"FIRST_NAME":"TagAdmin"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="gettagcustomcolumns"></a>
## Get Tag Custom Columns

- **Endpoint**: `getTagCustomColumnDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/getTagCustomColumnDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagcustomcolumns

Retrieves the default details of the custom columns

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/getTagCustomColumnDetails?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"customColName1":"Country","customColName3":"City","customColName2":"Location"}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="associatetagtoresource"></a>
## Associate Tag to Resource

- **Endpoint**: `associateTagtoResource`
- **Method**: `POST`
- **Path**: `/api/json/ncmtags/associateTagtoResource`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#associatetagtoresource

Associates a specific tag with a single resource

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/associateTagtoResource?apiKey=********&TAG_ID=501&RESOURCEID=1001
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag to be associated with the selected resource | long | - | No |
| RESOURCEID | The unique identifier of the resource to which the tag will be applied | long | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Device Associated with Tag successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrievetagname"></a>
## Retrieve Tag Name

- **Endpoint**: `getTagName`
- **Method**: `GET`
- **Path**: `/api/json/ncmtags/getTagName`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagname

Retrieves the name of a specific tag based on its unique identifier

**範例 URL**

```
http://localhost:8060/api/json/ncmtags/getTagName?apiKey=********&TAG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TAG_ID | The unique identifier of the tag whose name needs to be fetched | long | - | yes |

**範例回應** (HTTP 200)

```json
{"tagDisplayName":"Chennai","tagName":"Chennai","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
