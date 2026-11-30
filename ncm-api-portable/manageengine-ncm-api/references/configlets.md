# NCM REST API — Configlets

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html （27 個 API）

## 目錄

- [List Configlet Groups](#listconfigletgroups) — `GET /api/json/ncmconfiglets/listConfigletGroup`
- [Get a Configlet Details](#getaconfigletdetails) — `GET /api/json/ncmconfiglets/configletGroupPrereder`
- [List Configlets Associated with Group](#listconfigletsassociatedwithgroup) — `GET /api/json/ncmconfiglets/listConfigletsOfGroup`
- [Add Configlet Group](#addconfigletgroup) — `POST /api/json/ncmconfiglets/addConfigletGroup`
- [Edit Configlet Group](#editconfigletgroup) — `POST /api/json/ncmconfiglets/editConfigletGroup`
- [Delete Configlet Group](#deleteconfigletgroup) — `POST /api/json/ncmconfiglets/deleteConfigletGroup`
- [Create Configlet Regex](#createconfigletregex) — `POST /api/json/ncmconfiglets/addNCMRegex`
- [Update Configlet Regex](#updateconfigletregex) — `POST /api/json/ncmconfiglets/addNCMRegex`
- [Delete Configlet Regexes](#deleteconfigletregexes) — `POST /api/json/ncmconfiglets/deleteNCMRegex`
- [Get Configlet Regex Details](#getconfigletregexdetails) — `GET /api/json/ncmconfiglets/ncmRegexPrerender`
- [List All Configlet Regexes](#listallconfigletregexes) — `GET /api/json/ncmconfiglets/listAllNCMRegex`
- [Add Programmable Configlet](#addprogrammableconfiglet) — `POST /api/json/ncmconfiglets/addProConfiglets`
- [Update Programmable Configlet](#updateprogrammableconfiglet) — `POST /api/json/ncmconfiglets/addProConfiglets`
- [List Programmable Configlet](#listprogrammableconfiglet) — `GET /api/json/ncmconfiglets/listProConfiglets`
- [Get Configlet Variables](#getconfigletvariables) — `POST /api/json/ncmconfiglets/getConfigletVariables`
- [Programmable Configlet Execution Details](#programmableconfigletexecutiondetails) — `GET /api/json/ncmconfiglets/proConfigletsExecutionPrerender`
- [Get REST API Credentials](#getrestapicredentials) — `POST /api/json/ncmconfiglets/getRestAPICredentials`
- [Get All REST Templates](#getallresttemplates) — `GET /api/json/ncmconfiglets/getAllRESTTemplates`
- [Get TEST Template Details](#gettesttemplatedetails) — `GET /api/json/ncmconfiglets/getRESTTemplateDetails`
- [Get All REST Configlets](#getallrestconfiglets) — `GET /api/json/ncmconfiglets/getAllRESTOperations`
- [Get REST Configlet Details](#getrestconfigletdetails) — `GET /api/json/ncmconfiglets/getRESTConfigletDetails`
- [Execute REST API](#executerestapi) — `POST /api/json/ncmconfiglets/execAPI`
- [Execute REST Api and Get Result](#executerestapiandgetresult) — `POST /api/json/ncmconfiglets/execAPIAndGetResult`
- [Get REST Object List from a device](#getrestobjectlistfromadevice) — `POST /api/json/ncmconfiglets/getMKeyObjectList`
- [Retrieve REST Object Details](#retrieverestobjectdetails) — `GET /api/json/ncmconfiglets/getMKeyObjectDetails`
- [Get Associated REST Configlets](#getassociatedrestconfiglets) — `GET /api/json/ncmconfiglets/getRESTListActions`
- [Get REST Configlets History](#getrestconfigletshistory) — `GET /api/json/ncmconfiglets/getRESTConfigletHistory`

<a id="listconfigletgroups"></a>
## List Configlet Groups

- **Endpoint**: `listConfigletGroup`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/listConfigletGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listconfigletgroups

Retrieves all available configlet groups in NCM

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/listConfigletGroup?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEConfigletGroupList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMConfigletGroup__CONFIGLETGROUP_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMConfigletGroup__CONFIGLETGROUP_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMConfigletGroup__CONFIGLETGROUP_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMConfigletGroup__CONFIGLETGROUP_NAME, Column Index: NCMConfigletGroup__CONFIGLETGROUP_NAME, Sortable: Yes, Search: Yes
- Column Value: CONFIGLET_COUNT, Column Index: CONFIGLET_COUNT, Sortable: Yes, Search: No
- Column Value: NCMConfigletGroup__OWNER_NAME, Column Index: NCMConfigletGroup__OWNER_NAME, Sortable: Yes, Search: No
- Column Value: action, Column Index: action, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "CONFIGLET_COUNT": 3,
      "NCMConfigletGroup__OWNER_NAME": "admin",
      "NCMConfigletGroup__CONFIGLETGROUP_DESC": "",
      "NCMConfigletGroup__CONFIGLETGROUP_TYPE": "staticgroup",
      "id": 1,
      "NCMConfigletGroup__CONFIGLETGROUP_NAME": "SNMP Configlets"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getaconfigletdetails"></a>
## Get a Configlet Details

- **Endpoint**: `configletGroupPrereder`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/configletGroupPrereder`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getaconfigletdetails

Fetches pre-render details of a configlet group before update. Ensures accurate rendering with all linked configlet information.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/configletGroupPrereder?apiKey=********&group_id=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| group_id | ID of the configlet group | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "groupName": "SNMP Configlets",
  "groupType": "staticgroup",
  "groupDesc": "",
  "selected_entity_staticgroup": [
    {
      "hostName": "Cisco - SNMP Trap Settings for Access ports",
      "id": 20
    },
    {
      "hostName": "Enable SNMP v1/v2 Cisco",
      "id": 120
    },
    {
      "hostName": "SNMP_Disable",
      "id": 2
    }
  ],
  "groupId": 1,
  "unselected_configletGroups": [],
  "unselected_configlets": [
    {
      "hostName": "AlliedTelesis_87XX_Disable_Change_detection",
      "id": 8
    },
    {
      "hostName": "AlliedTelesis_87XX_Enable_Change_detection",
      "id": 303
    },
    {
      "hostName": "Arista - Copy Cert and Key Files",
      "id": 33
    }
  ],
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listconfigletsassociatedwithgroup"></a>
## List Configlets Associated with Group

- **Endpoint**: `listConfigletsOfGroup`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/listConfigletsOfGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listconfigletsassociatedwithgroup

Lists all configlets associated with a particular group. Used to view configurations grouped under a specific category.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/listConfigletsOfGroup?apiKey=********&group_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| group_id | ID of the configlet group | long | - | yes |
| jqgrid_id | jqgrid_id = DEConfigletGroupSubGridList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMTemplate__TEMPLATE_NAME, Column Index: NCMTemplate__TEMPLATE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__DESCRIPTION, Column Index: NCMTemplate__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__TEMPLATE_TYPE, Column Index: NCMTemplate__TEMPLATE_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__VENDOR_NAME, Column Index: NCMTemplate__VENDOR_NAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "3",
  "page": 1,
  "rows": [
    {
      "NCMTemplate__TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 20,
      "NCMTemplate__TEMPLATE_NAME": "Cisco - SNMP Trap Settings for Access ports",
      "NCMTemplate__DESCRIPTION": "Configures SNMP Trap Settings for all access ports",
      "NCMTemplate__VENDOR_NAME": "Cisco"
    },
    {
      "NCMTemplate__TEMPLATE_TYPE": "COMMAND_LINE_MODE",
      "id": 120,
      "NCMTemplate__TEMPLATE_NAME": "Enable SNMP v1/v2 Cisco",
      "NCMTemplate__DESCRIPTION": "This configlet is used to enable SNMP v1/v2 in Cisco Routers / Switches on multiple devices simultaneously",
      "NCMTemplate__VENDOR_NAME": "Cisco"
    },
    {
      "NCMTemplate__TEMPLATE_TYPE": "TFTP_FILE_TRANSFER_MODE",
      "id": 2,
      "NCMTemplate__TEMPLATE_NAME": "SNMP_Disable",
      "NCMTemplate__DESCRIPTION": "Disabling SNMP",
      "NCMTemplate__VENDOR_NAME": "Cisco"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addconfigletgroup"></a>
## Add Configlet Group

- **Endpoint**: `addConfigletGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/addConfigletGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addconfigletgroup

Adds a new configlet group with name, description, and type. Helps categorize configlets for organized configuration management.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/addConfigletGroup?apiKey=********&group_name=Network%20Audit%20Groups&group_desc=Subgroup%20for%20network%20audit%20configlets&group_type=subgroup&selected_entity=[101,102]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| group_name | Name of the configlet group | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| group_desc | Comment on purpose or characteristics of the configlet group | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| group_type | Specify the type of Configlet group to be created.<br>1. staticgroup — Use this option when creating a group consisting of Configlets.<br>2. subgroup — Use this option when creating a new Configlet group under an existing Configlet group. | - | ^(staticgroup\|subgroup)$ | yes |
| selected_entity | Params values can either be list of configlet Ids or list of configlet group Ids based on the group type.<br>If group_type is "staticgroup" then "selected_entity" is list of configlets<br>If group_type is "subgroup" then "selected_entity" is list of configlet group | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Configlet group added successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editconfigletgroup"></a>
## Edit Configlet Group

- **Endpoint**: `editConfigletGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/editConfigletGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#editconfigletgroup

Updates details of an existing configlet group

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/editConfigletGroup?apiKey=********&group_id=1&group_name=Updated%20SNMP%20Configlets&group_desc=Updated%20description%20for%20SNMP%20configlet%20group&group_type=staticgroup&selected_entity=[101,102]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| group_id | IDs of the configlet group that needs to be updated | long | - | yes |
| group_name | Updated name of the configlet group. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| group_desc | Updated comment on purpose or characteristics of the configlet group | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| group_type | Specify the type of configlet group need to be created<br>1. staticgroup - If group is created of configlets<br>2. subgroup - if the newly created configlet group is the group of existing configlet group | - | ^(staticgroup\|subgroup)$ | yes |
| selected_entity | Params values can either be list of configlet Ids or list of configlet group Ids based on the group type.<br>If group_type is "staticgroup" then "selected_entity" is list of configlets<br>If group_type is "subgroup" then "selected_entity" is list of configlet group | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Configlet group is updated successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deleteconfigletgroup"></a>
## Delete Configlet Group

- **Endpoint**: `deleteConfigletGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/deleteConfigletGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletgroup

Deletes the specified configlet group

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/deleteConfigletGroup?apiKey=********&group_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| group_id | ID of configlet group that needs to be deleted | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Configlet group is deleted successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="createconfigletregex"></a>
## Create Configlet Regex

- **Endpoint**: `addNCMRegex`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/addNCMRegex`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#createconfigletregex

Add a new NCM regex entry which is used for input validation on programmable configlet's parameters.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/addNCMRegex?apiKey=********&displayname=IP%20Address%20Validation&value=^(?:[0-9]{1,3}/ ){3}[0-9]{1,3}$&description=Validates%20IPv4%20address%20inputs
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| displayname | Display name of the regex. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| value | Regex pattern to be added. | - | [^<>]+ | yes |
| description | Comment on purpose/usage of the regex | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "NCM regex added successfully",
  "regexId": 301,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updateconfigletregex"></a>
## Update Configlet Regex

- **Endpoint**: `addNCMRegex`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/addNCMRegex`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#updateconfigletregex

Updated the existing regex which is used for input validation on programmable configlet's parameters.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/addNCMRegex?regexId=301&apiKey=********&displayname=Port%20Validation&value=^[0-9]{1,5}$&description=Validates%20port%20range%201-65535
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| displayname | Display name of the regex. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| value | Regex pattern to be added. | - | [^<>]+ | yes |
| description | Comment on purpose/usage of the regex | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| regexId | Unique Id of the regex. Mandatory when updated an existing regex | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "NCM regex updated successfully",
    "regexId": 1,
    "isSuccess": true
  }
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deleteconfigletregexes"></a>
## Delete Configlet Regexes

- **Endpoint**: `deleteNCMRegex`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/deleteNCMRegex`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletregexes

Deletes one or more regex entries

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/deleteNCMRegex?apiKey=********&regexIds=[301,302,303]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| regexIds | List of regex IDs to be deleted | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Regexes are successfully deleted",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigletregexdetails"></a>
## Get Configlet Regex Details

- **Endpoint**: `ncmRegexPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/ncmRegexPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletregexdetails

Fetches pre-render details of a specific regex. Used before editing for preview

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/ncmRegexPrerender?regexId=301&apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| regexId | ID of the regex entry. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "displayname": "Checksum",
  "description": "Regex to validate checksum input",
  "value": "^[a-fA-F0-9]{32}$",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallconfigletregexes"></a>
## List All Configlet Regexes

- **Endpoint**: `listAllNCMRegex`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/listAllNCMRegex`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listallconfigletregexes

Lists all regex patterns configured.Useful for reviewing and managing regex definitions.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/listAllNCMRegex?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DENCMRegexList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMRegex__REGEX_DISPNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMRegex__REGEX_DISPNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMRegex__REGEX_DISPNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: REGEX_DISPNAME, Column Index: NCMRegex__REGEX_DISPNAME, Sortable: Yes, Search: Yes
- Column Value: REGEX, Column Index: NCMRegex__REGEX, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMRegex__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: CREATED_BY, Column Index: NCMRegex__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_BY, Column Index: NCMRegex__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_TIME, Column Index: NCMRegex__LAST_MODIFIED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 3,
  "records": "3",
  "page": 1,
  "rows": [
    {
      "id": 4,
      "CREATED_BY": "SYSTEM",
      "REGEX": "^[p{L}p{N}]+$",
      "LAST_MODIFIED_BY": "[NA]",
      "DESCRIPTION": "[NA]",
      "REGEX_DISPNAME": "Alpha Numeric"
    },
    {
      "id": 301,
      "CREATED_BY": "admin",
      "REGEX": "^[a-fA-F0-9]{32}$",
      "LAST_MODIFIED_BY": "[NA]",
      "DESCRIPTION": "Regex to validate checksum input",
      "REGEX_DISPNAME": "Checksum"
    },
    {
      "id": 3,
      "CREATED_BY": "SYSTEM",
      "REGEX": "^[1-9]d*$",
      "LAST_MODIFIED_BY": "[NA]",
      "DESCRIPTION": "[NA]",
      "REGEX_DISPNAME": "Positive Integer"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addprogrammableconfiglet"></a>
## Add Programmable Configlet

- **Endpoint**: `addProConfiglets`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/addProConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addprogrammableconfiglet

Add a new programmable configlet for automation or device configuration. Allows defining commands, variables, define multiple conditions , loop over data fetched from device, and data-driven scripts for advanced programmatic configuration management.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/addProConfiglets?apiKey=********&configlet_name="Show%20Version"&description="show%20command%20execution"&vendor="Cisco"&device_execution_mode="Multiple_Device"&BACKUP_BEFORE_TEMPLATE=true&BACKUP_AFTER_TEMPLATE=true&variables=[]&configlet_content="$device.execute("show version")"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| variables | List of variables available on the configlet. Each variable is represented as a JSON object within an array, defining how input values are collected when the configlet is executed.<br>[ { "name": "", "displayname": "", "description": "", "type": "", "default_value": "", "is_hidden": "", "variable_type": "USERDEFINED" }<br>] | JSONArray | - | yes |
| configlet_content | Configuration content or script. | String | - | yes |
| configlet_name | Name of the configlet. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| description | Comment on purpose , scope and usage of the configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| BACKUP_BEFORE_TEMPLATE | Specifies whether to backup the configuration before applying the template | boolean | - | No |
| BACKUP_AFTER_TEMPLATE | Specifies whether to backup the configuration after applying the template | boolean | - | No |
| vendor | Vendor name with which the configlet should be associated | - | ^([p{L}p{N}s-()])+$ | No |
| device_execution_mode | Mode for configlet execution on the device.<br>1. Multiple_Device - Configlet can be executed on multiple devices with same input parameters<br>2. Single_Device - Configlets can be executed only on 1 device at a time | - | (Multiple_Device\|Single_Device) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Programmable configlet Upgrade Cisco Switches is added successfully.",
    "isSuccess": true
  }
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updateprogrammableconfiglet"></a>
## Update Programmable Configlet

- **Endpoint**: `addProConfiglets`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/addProConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#updateprogrammableconfiglet

Updates a new programmable configlet for automation or device configuration. Allows defining commands, variables, define multiple conditions , loop over data fetched from device, and data-driven scripts for advanced programmatic configuration management.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/addProConfiglets?apiKey=********&configlet_id=101&configlet_name="Show%20Version"&description="Revised%20content%20for%20Cisco%20switch"&vendor="Cisco"&device_execution_mode="Single_Device"&BACKUP_BEFORE_TEMPLATE=true&variables=[]&configlet_content="$device.execute("show version")"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| variables | List of variables available on the configlet.Each variable is represented as a JSON object within an array, defining how input values are collected when the configlet is executed.<br>[<br>{"name":, "displayname":, "description":, "type":, "default_value":, "is_hidden":, "variable_type":"USERDEFINED"} ] Variable input "types" can be TEXT,PASSWORD,MULTISELECT,LIST,OPTIONS,BOOLEAN "variable_type" can be either "USERDEFINED" or "PREDEFINED". NCM's default variables like server addresses are categorized as "PREDEFINED" | JSONArray | - | yes |
| configlet_content | Configuration content or script. | String | - | yes |
| configlet_name | Name of the configlet. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| configlet_id | Id of the programmable configlet. Mandatory while updating the configlet | long | - | No |
| description | Comment on purpose , scope and usage of the configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| BACKUP_BEFORE_TEMPLATE | Specifies whether to backup the configuration before applying the template | boolean | - | No |
| BACKUP_AFTER_TEMPLATE | Specifies whether to backup the configuration after applying the template | boolean | - | No |
| vendor | Vendor name with which the configlet should be associated | - | ^([p{L}p{N}s-()])+$ | No |
| device_execution_mode | Mode for configlet execution on the device.<br>1. Multiple_Device - Configlet can be executed on multiple devices with same input parameters<br>2. Single_Device - Configlets can be executed only on 1 device at a time | - | (Multiple_Device\|Single_Device) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Programmable configlet Upgrade Cisco Switches is updated successfully.",
    "isSuccess": true
  }
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listprogrammableconfiglet"></a>
## List Programmable Configlet

- **Endpoint**: `listProConfiglets`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/listProConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listprogrammableconfiglet

Lists all programmable configlets available. Used to view and manage advanced automation templates.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/listProConfiglets?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEProConfigletsList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: DESCRIPTION, Column Index: NCMTemplate__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: OWNER_NAME, Column Index: NCMTemplate__OWNER_NAME, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_TIME, Column Index: NCMTemplate__LAST_MODIFIED_TIME, Sortable: Yes, Search: No
- Column Value: TEMPLATE_TYPE, Column Index: NCMTemplate__TEMPLATE_TYPE, Sortable: Yes, Search: Yes
- Column Value: VENDOR_NAME, Column Index: NCMTemplate__VENDOR_NAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "4",
  "page": 1,
  "rows": [
   
    {
      "VENDOR_NAME": "Cisco",
      "TEMPLATE_NAME": "Cisco Stack Switches - Firmware Upgrade",
      "DESCRIPTION": "Upgrades firmware for provided slots in the range.",
      "OWNER_NAME": "system",
      "TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 21
    },
    {
      "VENDOR_NAME": "Cumulus",
      "TEMPLATE_NAME": "Cumulus - VLAN Creation ",
      "DESCRIPTION": "This configlet is used to create VLAN in Cumulus devices.",
      "OWNER_NAME": "system",
      "TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 28
    },
    {
      "VENDOR_NAME": "Cisco",
      "TEMPLATE_NAME": "Device Banner Configuration",
      "DESCRIPTION": "Configuring banner for devices",
      "OWNER_NAME": "system",
      "TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 22
    },
    {
      "VENDOR_NAME": "HPE",
      "TEMPLATE_NAME": "HP Switch - Password change",
      "DESCRIPTION": "Change password for HP Switch",
      "OWNER_NAME": "system",
      "TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 29
    },
    {
      "VENDOR_NAME": "Juniper",
      "TEMPLATE_NAME": "Juniper SRX - Enable Syslogs",
      "DESCRIPTION": " Enable syslogs for Juniper SRX firewalls",
      "OWNER_NAME": "system",
      "TEMPLATE_TYPE": "PROG_CONFIGLET_MODE",
      "id": 31
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigletvariables"></a>
## Get Configlet Variables

- **Endpoint**: `getConfigletVariables`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/getConfigletVariables`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletvariables

Retrieves variable/parameter definitions from a configlet template.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getConfigletVariables?apiKey=********&template_content=copy%20${SOURCE_FILE_NAME}%20${DESTINATION_FILE_NAME}&isEdit=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| template_content | Content of the configlet which has to be applied over the device | String | - | No |
| isEdit | Indicates whether it’s in edit mode.or a yet-create configlet | boolean | - | No |
| template_id | Id of the programmable configlet | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "types": [
    {
      "name": "Dropdown",
      "id": "LIST"
    },
    {
      "name": "Multi-Select",
      "id": "MULTISELECT"
    },
    {
      "name": "Password",
      "id": "PASSWORD"
    },
    {
      "name": "Option",
      "id": "OPTIONS"
    },
    {
      "name": "Boolean",
      "id": "BOOLEAN"
    },
    {
      "name": "Text",
      "id": "TEXT"
    }
  ],
  "custom_variables": [
    {
      "default_values": "",
      "displayname": "Range",
      "name": "range",
      "description": "Slots to be upgraded in the stack",
      "type": "TEXT",
      "userdefined": true,
      "mapped_regex": {
        "name": "Positive Integer",
        "id": 3,
        "value": "^[1-9]d*$"
      },
      "isHidden": false
    },
    {
      "default_values": "",
      "displayname": "Source file name",
      "name": "SOURCE_FILE_NAME",
      "description": "Source firmware file to be upgraded.",
      "type": "TEXT",
      "userdefined": true,
      "mapped_regex": {
        "id": 0
      },
      "isHidden": false
    },
    {
      "default_values": "",
      "displayname": "Destination file name",
      "name": "DESTINATION_FILE_NAME",
      "description": "Destination firmware file in the device.",
      "type": "TEXT",
... (截斷，完整共 87 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="programmableconfigletexecutiondetails"></a>
## Programmable Configlet Execution Details

- **Endpoint**: `proConfigletsExecutionPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/proConfigletsExecutionPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#programmableconfigletexecutiondetails

Fetches pre-execution details for a configlet before deployment(i.e before applying them on the device)

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/proConfigletsExecutionPrerender?apiKey=********&configlet_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| configlet_id | Id of the programmable configlet. Mandatory while updating the configlet | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "TEMPLATE_NAMES": [
    "Cisco_Syslog_Configurations",
    "SNMP_Disable",
    "Cisco_Change_Password_Script",
    "Cisco_PIX_ASA_7_x_Forward_Syslog_Script",
    "AlliedTelesis_87XX_Disable_Change_detection",
    "Fortigate_Firewall_V4_Enable_Change_detection",
    "DHCP Snooping Vlan",
    "Cisco_Show_Version_Script",
    "Show Version Script"
  ],
  "VendorName": "Cisco",
  "Description": "Changes the description of the interfaces with the matching string",
  "TemplateType": "PROG_CONFIGLET_MODE",
  "templateId": 19,
  "TemplateContents": "#foreach( $interface in $device.interfaces() )n#set( $desc = $device.execute(""show interfaces $interface description"") )n#if( $desc.toString().contains($match_string) )n$device.execute(""config t"")n$device.execute(""interface $interface"")n$device.execute(""description $new_description"")n$device.execute(""end"")n#endn#end",
  "VENDOR_NAMES": [
    {
      "DisplayName": "All",
      "Name": "All"
    },
    {
      "DisplayName": "HPE (3Com)",
      "Name": "3Com"
    },
    {
      "DisplayName": "Acme Packet",
      "Name": "AcmePacket"
    },
    {
      "DisplayName": "ZTE",
      "Name": "ZTE"
    },
    {
      "DisplayName": "ZyXEL",
      "Name": "ZyXEL"
    }
  ],
  "BACKUP_BEFORE_TEMPLATE": true,
  "ConfigletTypes": {
    "ADVANCED_COMMAND_LINE_MODE": "Advanced Script Execution Mode",
    "COMMAND_LINE_MODE": "Script Execution Mode",
    "TFTP_FILE_TRANSFER_MODE": "File Transfer Mode",
    "PROG_CONFIGLET_MODE": "Programmable Configlets Mode"
  },
  "executionContext": "Multiple_Device",
  "BACKUP_AFTER_TEMPLATE": true,
  "TemplateName": "Cisco - Change Interface Description",
  "LOGIN_NAME": "system"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrestapicredentials"></a>
## Get REST API Credentials

- **Endpoint**: `getRestAPICredentials`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/getRestAPICredentials`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestapicredentials

(Deprecated)
This API returns REST API credential details for specific devices and retrieves REST API parameters used in REST template configurations. When used to fetch REST Template parameters, the response will exclude REST_PARAM_VALUES entry which are the actual credential values saved for particular devices.
Deprecation Notice:
This endpoint will be replaced by two new APIs:
getRestAPIParameters — to fetch parameters for a specific REST template.
getCredentials — to retrieve credential details.
As part of this change:
The HTTP method will be updated from POST to GET.
The only supported parameter will be restTemplateId.
This endpoint will be limited to returning details for a specific REST template.
Documentation will be updated once the new credential revamp is rolled out.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getRestAPICredentials?apiKey=********&restTemplateId=101&isViewOnly=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceIds | The list of resource (device) IDs for which REST API credentials are being fetched. | JSONArray | - | yes |
| restTemplateId | The unique identifier of the REST template. Required when fetching parameters for a specific REST template.<br>restTemplateId can be retrieved from getAllRESTTemplates API | long | - | No |
| isViewOnly | UI flag indicating the purpose of the API call: set to true when fetching parameters list for REST template details, and false when fetching credentials. | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
    "CHECK_REST_API": true,
    "REST_API_SUPPORTED": true,
    "PARAMS": [
        {
            "paramOrder": 1,
            "isUserInput": true,
            "default_Value": "1.1.1.1",
            "paramDisplayName": "Host / Domain",
            "dataType": "STRING",
            "paramName": "RemoteHost",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 2,
            "isUserInput": true,
            "default_Value": "HTTPS",
            "paramDisplayName": "Protocol",
            "dataType": "SWITCH",
            "options": [
                {
                    "value": "HTTP",
                    "key": "http"
                },
                {
                    "value": "HTTPS",
                    "key": "https"
                }
            ],
            "paramName": "protocol",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 4,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Username",
            "dataType": "STRING",
            "paramName": "username",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 5,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Password",
            "dataType": "PASSWORD",
            "paramName": "password",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 6,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Enable Password",
            "dataType": "PASSWORD",
... (截斷，完整共 100 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallresttemplates"></a>
## Get All REST Templates

- **Endpoint**: `getAllRESTTemplates`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getAllRESTTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getallresttemplates

This API retrieves a list of all REST device templates available in NCM.
It is primarily used to populate a grid in the UI and therefore includes pagination details in the response.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getAllRESTTemplates?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = restTemplates<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = DeviceRESTTemplate__DISPLAYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = DeviceRESTTemplate__DISPLAYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"DeviceRESTTemplate__DISPLAYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DISPLAYNAME, Column Index: DeviceRESTTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: DeviceRESTTemplate__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: BASE_OS_VERSION, Column Index: DeviceRESTTemplate__BASE_OS_VERSION, Sortable: Yes, Search: Yes
- Column Value: BASE_URL_FORMAT, Column Index: DeviceRESTTemplate__BASE_URL_FORMAT, Sortable: Yes, Search: Yes
- Column Value: VENDOR, Column Index: DeviceRESTTemplate__VENDOR, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "-1",
    "page": 1,
    "rows": [
        {
            "DISPLAYNAME": "FortiOS REST API",
            "BASE_URL_FORMAT": "",
            "DESCRIPTION": "This device template is derived from FortiOS REST API version v6.0.4. Few APIs that are added / enhanced in this template may not work in the older versions.",
            "VENDOR": "Fortinet",
            "id": 1,
            "BASE_OS_VERSION": "6.0.4",
            "DT_COUNT": 6,
            "NAME": "FortiOS"
        },
        {
            "DISPLAYNAME": "Checkpoint Firewall REST API",
            "BASE_URL_FORMAT": "",
            "DESCRIPTION": "This device template is derived from Checkpoint R80.30 version. Few APIs that are added / enhanced in this template may not work in the older versions.",
            "VENDOR": "Checkpoint",
            "id": 8,
            "BASE_OS_VERSION": "R80.30",
            "DT_COUNT": 3,
            "NAME": "Checkpoint"
        },
        {
            "DISPLAYNAME": "HPE Aruba OS REST API",
            "BASE_URL_FORMAT": "",
            "DESCRIPTION": "This device template is derived from HPE Aruba OS Release 16.11. Few APIs that are added / enhanced in this template may not work in the older versions.",
            "VENDOR": "HPE",
            "id": 6,
            "BASE_OS_VERSION": "16.11",
            "DT_COUNT": 3,
            "NAME": "HPEArubaOS"
        },
        {
            "DISPLAYNAME": "PAN-OS REST API",
            "BASE_URL_FORMAT": "",
            "DESCRIPTION": "This device template is derived from PAN REST API version v9.0. Few APIs that are added / enhanced in this template may not work in the older versions.",
            "VENDOR": "PaloAlto",
            "id": 2,
            "BASE_OS_VERSION": "9.0",
            "DT_COUNT": 3,
            "NAME": "PanOS"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="gettesttemplatedetails"></a>
## Get TEST Template Details

- **Endpoint**: `getRESTTemplateDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getRESTTemplateDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#gettesttemplatedetails

This API retrieves detailed information for a specific REST template.
The response includes key attributes such as:
Template name and description
Associated vendor and base OS version
To view credential parameters for a specific template, refer to the getRestAPICredentials API.
To view rest configlets for a specific template, refer to the getRESTConfigletDetails API.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getRESTTemplateDetails?apiKey=********&restTemplateId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| restTemplateId | The unique identifier of the REST template for which details are being fetched.<br>restTemplateId can be retrieved from getAllRESTTemplates API | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "restEnabled": true,
    "restTemplateId": 1,
    "restBaseUrl": "",
    "restVendor": "Fortinet",
    "restDesc": "This device template is derived from FortiOS REST API version v6.0.4. Few APIs that are added / enhanced in this template may not work in the older versions.",
    "restDisplayName": "FortiOS REST API",
    "restBaseVersion": "6.0.4",
    "restName": "FortiOS"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallrestconfiglets"></a>
## Get All REST Configlets

- **Endpoint**: `getAllRESTOperations`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getAllRESTOperations`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getallrestconfiglets

This API retrieves the list of all REST Configlets associated with a specific REST template or all the REST Configlets if no rest template id is provided.
It is primarily used to populate a grid in the UI and therefore includes pagination details in the response.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getAllRESTOperations?apiKey=********&restTemplate=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| restTemplate | The unique identifier of the REST Device Template for which the list is being fetched.<br>restTemplate can be retrieved from getAllRESTTemplates API | String | - | No |
| jqgrid_id | jqgrid_id = restConfiglets<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = DeviceRESTTemplate__DISPLAYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = DeviceRESTTemplate__DISPLAYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"DeviceRESTTemplate__DISPLAYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: TEMPLATE_NAME, Column Index: DeviceRESTTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NAME, Column Index: DeviceRESTOperation__NAME, Sortable: Yes, Search: Yes
- Column Value: API_URL, Column Index: DeviceRESTOperation__API_URL, Sortable: Yes, Search: Yes
- Column Value: BASE_OS_VERSION, Column Index: DeviceRESTTemplate__BASE_OS_VERSION, Sortable: Yes, Search: Yes
- Column Value: REQUEST_TYPE, Column Index: DeviceRESTOperation__REQUEST_TYPE, Sortable: Yes, Search: Yes
- Column Value: CREATEDBY, Column Index: DeviceRESTOperation__CREATEDBY, Sortable: Yes, Search: Yes
- Column Value: VENDOR, Column Index: DeviceRESTTemplate__VENDOR, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "3",
  "page": 1,
  "rows": [
    {
      "API_URL": "/api/v2/cmdb/firewall/address",
      "TEMPLATE_NAME": "FortiOS REST API",
      "FAVOURITE": true,      
      "VENDOR": "Fortinet",
      "REQUEST_TYPE": "POST",
      "id": 1,
      "CREATEDBY": "SYSTEM",
      "BASE_OS_VERSION": "6.0.4",
      "actions": {"json":[{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"POST","PARAMS":"{'mKeySelection':'false','includeAllParams':'true', 'restricted':'true'}","KEY":"Add","URL":"/api/v2/cmdb/firewall/address","ACTIONID":13,"NAME":"Add"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"PUT","PARAMS":"{'prepopulation':'true','includeAllParams':'true','readOnlyParams':['type'], 'restricted':'true'}","KEY":"Edit","URL":"/api/v2/cmdb/firewall/address/$name","ACTIONID":14,"NAME":"Edit"},{"PLOT_TYPE":"GRID","REQUEST_TYPE":"GET","PARAMS":"{'mKeySelection':'false'}","subActions":"{'header':['Add'],'row':['View','Edit','Rename','Delete'],'grid_id':'fortios_address','readOnlyOperations':['View']}","KEY":"List","URL":"/api/v2/cmdb/firewall/address","ACTIONID":15,"NAME":"View All"},{"PLOT_TYPE":"VIEW_FORM","REQUEST_TYPE":"GET","PARAMS":"{'includeAllParams':'true','prepopulation':'true'}","subActions":"{'header':['Edit','Rename','Delete']}","KEY":"View","URL":"/api/v2/cmdb/firewall/address/$name","ACTIONID":16,"NAME":"View Object"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"PUT","PARAMS":"{'includedParams':['name'], 'restricted':'true'}","KEY":"Rename","URL":"/api/v2/cmdb/firewall/address/$name","ACTIONID":17,"NAME":"Rename"},{"PLOT_TYPE":"DELETE_FORM","REQUEST_TYPE":"DELETE","PARAMS":"{'includeAllParams':'true','prepopulation':'true', 'restricted':'true'}","KEY":"Delete","URL":"/api/v2/cmdb/firewall/address/$name","ACTIONID":18,"NAME":"Delete"}]},
      "NAME": "Address"
    },
    {
      "API_URL": "/Objects/Addresses",
      "TEMPLATE_NAME": "PAN-OS REST API",
      "FAVOURITE": true,
      "VENDOR": "PaloAlto",
      "REQUEST_TYPE": "POST",
      "id": 2,
      "CREATEDBY": "SYSTEM",
      "BASE_OS_VERSION": "9.0",
      "actions": {"json":[{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"POST","PARAMS":"{'mKeySelection':'false','includeAllParams':'true', 'restricted':'true'}","KEY":"Add","URL":"/Objects/Addresses","ACTIONID":115,"NAME":"Add"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"PUT","PARAMS":"{'prepopulation':'true','includeAllParams':'true', 'restricted':'true'}","KEY":"Edit","URL":"/Objects/Addresses","ACTIONID":116,"NAME":"Edit"},{"PLOT_TYPE":"GRID","REQUEST_TYPE":"GET","PARAMS":"{'mKeySelection':'false','includedParams':[]}","subActions":"{'header':['Add'],'row':['View','Edit','Rename','Delete'],'grid_id':'panos_address','readOnlyOperations':['View']}","KEY":"List","URL":"/Objects/Addresses","ACTIONID":117,"NAME":"View All"},{"PLOT_TYPE":"VIEW_FORM","REQUEST_TYPE":"GET","PARAMS":"{'prepopulation':'true','includeAllParams':'true'}","subActions":"{'header':['Edit','Rename','Delete']}","KEY":"View","URL":"/Objects/Addresses","ACTIONID":118,"NAME":"View Object"},{"PLOT_TYPE":"DELETE_FORM","REQUEST_TYPE":"DELETE","PARAMS":"{'prepopulation':'true','includeAllParams':'true', 'paramsToSendDevice':['name'], 'restricted':'true'}","KEY":"Delete","URL":"/Objects/Addresses","ACTIONID":119,"NAME":"Delete"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"POST","PARAMS":"{'prepopulation':'true','includedParams':['name'], 'extraParams':[{'name':'action', 'default-value':'rename', 'userinput':'false', 'paramType':'POST_PARAM', 'paramOrder':'2'}, {'name':'newname', 'displayName':'New Name', 'userinput':'true', 'mandatory':'true', 'paramType':'POST_PARAM', 'additionalDetails':{'size':'63'}, 'paramOrder':'3'}], 'restricted':'true'}","KEY":"Rename","URL":"/Objects/Addresses","ACTIONID":120,"NAME":"Rename"}]},
      "NAME": "Address"
    },
    {
      "API_URL": "/api/v2/cmdb/firewall/addrgrp",
      "TEMPLATE_NAME": "FortiOS REST API",
      "FAVOURITE": true,
      "VENDOR": "Fortinet",
      "REQUEST_TYPE": "POST",
      "id": 3,
      "CREATEDBY": "SYSTEM",
      "BASE_OS_VERSION": "6.0.4",
      "actions": {"json":[{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"POST","PARAMS":"{'mKeySelection':'false','prepopulation':'true','includeAllParams':'true', 'restricted':'true'}","KEY":"Add","URL":"/api/v2/cmdb/firewall/addrgrp","ACTIONID":25,"NAME":"Add"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"PUT","PARAMS":"{'includeAllParams':'true','prepopulation':'true', 'restricted':'true'}","KEY":"Edit","URL":"/api/v2/cmdb/firewall/addrgrp/$name","ACTIONID":26,"NAME":"Edit"},{"PLOT_TYPE":"GRID","REQUEST_TYPE":"GET","PARAMS":"{'mKeySelection':'false'}","subActions":"{'header':['Add'],'row':['View','Edit','Rename','Delete'],'grid_id':'fortios_addrgrp','readOnlyOperations':['View']}","KEY":"List","URL":"/api/v2/cmdb/firewall/addrgrp","ACTIONID":27,"NAME":"View All"},{"PLOT_TYPE":"VIEW_FORM","REQUEST_TYPE":"GET","PARAMS":"{'includeAllParams':'true','prepopulation':'true'}","subActions":"{'header':['Edit','Rename','Delete']}","KEY":"View","URL":"/api/v2/cmdb/firewall/addrgrp/$name","ACTIONID":28,"NAME":"View Object"},{"PLOT_TYPE":"EXECUTE_FORM","REQUEST_TYPE":"PUT","PARAMS":"{'includedParams':['name'], 'restricted':'true'}","KEY":"Rename","URL":"/api/v2/cmdb/firewall/addrgrp/$name","ACTIONID":29,"NAME":"Rename"},{"PLOT_TYPE":"DELETE_FORM","REQUEST_TYPE":"DELETE","PARAMS":"{'includeAllParams':'true','prepopulation':'true', 'restricted':'true'}","KEY":"Delete","URL":"/api/v2/cmdb/firewall/addrgrp/$name","ACTIONID":30,"NAME":"Delete"}]},
      "NAME": "Address Group"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrestconfigletdetails"></a>
## Get REST Configlet Details

- **Endpoint**: `getRESTConfigletDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getRESTConfigletDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestconfigletdetails

This API retrieves the list of all REST Configlets associated with a specific REST template.
List of all REST Configlets will be returned if no template id is provided.
The response includes the IDs of the Configlets and the corresponding APIs used by each.
For detailed information on individual Configlets and their operations, refer to the getAllRESTOperations API.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getRESTConfigletDetails?apiKey=********&restTemplateId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| restTemplateId | The unique identifier of the REST Device Template for which the list is being fetched.<br>restTemplateId can be retrieved from getAllRESTTemplates API | long | - | No |
| jqgrid_id | jqgrid_id = restTemplateConfiglets<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = DeviceRESTOperation__NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = DeviceRESTOperation__NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"DeviceRESTOperation__NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NAME, Column Index: DeviceRESTOperation__NAME, Sortable: Yes, Search: Yes
- Column Value: API_URL, Column Index: DeviceRESTOperation__API_URL, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "API_URL": "/api/v2/cmdb/firewall/policy",
            "NAME": "Policy"
        },
        {
            "API_URL": "/api/v2/cmdb/firewall/policy6",
            "NAME": "IPv6 Policy"
        },
        {
            "API_URL": "/api/v2/cmdb/firewall/address",
            "NAME": "Address"
        },
        {
            "API_URL": "/api/v2/cmdb/firewall/address6",
            "NAME": "IPv6 Address"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executerestapi"></a>
## Execute REST API

- **Endpoint**: `execAPI`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/execAPI`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapi

This API executes a specified REST Configlet on a target device within NCM.
It is typically used to trigger REST-based configurations or operations defined in the Configlet as actions.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/execAPI?apiKey=********&resourceId=305&operationId=1&action=Add&apiURLParams={extraParam:value}&postJSONData={name:test_address,subnet:192.168.1.0/24}&annotation=Add%20new%20address%20object
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | The identifier of the device on which the operation should be performed. Use this when executing on a single device. Although marked as optional, either resourceId or resourceIds must be provided for the API to function. | long | - | No |
| operationId | The unique identifier of the REST Configlet being executed.<br>operationId can be retrieved from getAllRESTOperations API | long | - | yes |
| action | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions — for example: viewAll, add, delete, edit, etc.<br>List of actions can be checked in getAllRESTOperations API | String | - | yes |
| resourceIds | Used when executing the operation on multiple devices. Either resourceId or resourceIds is required, even though both are marked as optional.<br>Note: Not all actions support multi-device execution. Please review the Configlet details before invoking the API with this parameter. | JSONArray | - | No |
| apiURLParams | A stringified JSON object containing additional query parameters required by the API URL for the specified Configlet. | String | - | No |
| mKey | The unique identifier (Managed Key) of the object on the device on which the operation is being performed. MKeys differ between vendors. Refer to the vendor’s API documentation, as well as the Configlet and action details, to determine the correct value.<br>renderExecuteRESTAPI contains the details abour mKey for each action | String | - | No |
| postJSONData | The JSON body that will be sent in the API request to the device.<br>Use the renderExecuteRESTAPI API to fetch details about the required body parameters. | String | - | No |
| postData | The data payload forwarded with the API call to the device.<br>Use the renderExecuteRESTAPI API to fetch details about the required post parameters. | String | - | No |
| initialData | Stores the current configuration of the object before executing the Configlet. This enables comparison between the pre-execution and post-execution configurations.<br>Use the getMKeyObjectDetails API to retrieve the current configuration. | String | - | No |
| annotation | Used to include additional context or notes for this particular execution. Helps identify or trace executions in the REST execution history grid. It can also assist administrators in tracking requests that require approval before execution. | String | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |

**範例回應** (HTTP 200)

```json
{
 "isSuccess":true,
"NEED_APPROVAL": false,
"statusMsg":"Operation executed Successfully"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executerestapiandgetresult"></a>
## Execute REST Api and Get Result

- **Endpoint**: `execAPIAndGetResult`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/execAPIAndGetResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapiandgetresult

This API functions similarly to the execAPI API but is designed specifically for Configlets where the device response is returned in CLI format.
In NCM, it is primarily used for Arista-related Configlets.
For all other Configlets, use the execAPI API instead.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/execAPIAndGetResult?apiKey=********&resourceId=305&operationId=15&action=Add&postJSONDataname:test_address,subnet:192.168.1.0/24}
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | The identifier of the device on which the operation should be performed. | long | - | No |
| operationId | The unique identifier of the REST Configlet being executed.<br>operationId can be retrieved from getAllRESTOperations API | long | - | yes |
| action | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions.<br>List of actions can be checked in getAllRESTOperations API | String | - | yes |
| postJSONData | The JSON body that will be sent in the API request to the device.<br>Use the renderExecuteRESTAPI API to fetch details about the required body parameters. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "devResponse": {
        "statusMsg": "",
        "response": "Actual device response redacted due to security reasons",
        "isSuccess": true
    },
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrestobjectlistfromadevice"></a>
## Get REST Object List from a device

- **Endpoint**: `getMKeyObjectList`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfiglets/getMKeyObjectList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestobjectlistfromadevice

This API functions similarly to the execAPI API but is designed specifically for Configlet actions where the device response returns a list of objects.
It is equivalent to performing the “View All” operation from the UI and is always used to retrieve object lists from the device.
This API should be used only for actions categorized as LIST.
In NCM, each such action has a predefined grid ID, and the returned data is formatted accordingly.
The response also includes grid column details to support proper rendering in the UI.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getMKeyObjectList?apiKey=********&resourceId=305&operationId=15&action=List&postJSONData={extraParam:value}
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | The identifier of the device on which the operation should be performed. | long | - | yes |
| operationId | The unique identifier of the REST Configlet being executed.<br>operationId can be retrieved from getAllRESTOperations API | long | - | yes |
| action | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions.<br>List of actions can be checked in getAllRESTOperations API | String | - | yes |
| postJSONData | The JSON body that will be sent in the API request to the device.<br>Use the renderExecuteRESTAPI API to fetch details about the required body parameters. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "grid_id": "arista_ip_prefix_list",
    "colModelList": [
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.prefixListName",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "ip_prefix_list",
            "index": "ip_prefix_list",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.sequenceNo",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "seqno",
            "index": "seqno",
            "sortable": ""
        },
        {
            "formatter": "formatFortiOSPolicyAction",
            "search": "",
            "hidden": false,
            "displayName": "reportfilter.filtertype",
            "classes": "pointer",
            "searchtype": "",
            "name": "filterType",
            "index": "filterType",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.ipAddressPrefix",
            "classes": "pointer",
            "searchtype": "",
            "name": "prefix",
            "index": "prefix",
            "sortable": ""
        },
        {
            "formatter": "formatCheckUndefinedHiphen",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.minPrefixLength",
            "classes": "pointer",
            "searchtype": "",
            "name": "ge",
            "index": "ge",
            "sortable": ""
        },
... (截斷，完整共 114 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="retrieverestobjectdetails"></a>
## Retrieve REST Object Details

- **Endpoint**: `getMKeyObjectDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getMKeyObjectDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#retrieverestobjectdetails

This API retrieves the configuration details of a specified object on the device.
For example, it can be used to fetch details of an address or similar configuration entity on the device.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getMKeyObjectDetails?apiKey=********&resourceId=305&operationId=101&actionStr=View&apiURLParams={extraParam:value}
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | The identifier of the device on which the operation should be performed. | long | - | yes |
| operationId | The unique identifier of the REST Configlet being executed.<br>operationId can be retrieved from getAllRESTOperations API | long | - | yes |
| actionStr | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions.<br>List of actions can be checked in getAllRESTOperations API | String | - | yes |
| mKey | The unique identifier (Managed Key) of the object on the device on which the operation is being performed. MKeys differ between vendors. Refer to the vendor’s API documentation, as well as the Configlet and action details, to determine the correct value.<br>renderExecuteRESTAPI can be used to see the details about mKey for each action | String | - | No |
| apiURLParams | A stringified JSON object containing additional query parameters required by the API URL for the specified Configlet.<br>renderExecuteRESTAPI contains the details about apiURLParams for each action. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "",
  "response": {
    "is_jumbo_enabled": false,
    "vlan_id": 2,
    "is_primary_vlan": false,
    "is_dhcp_server_enabled": false,
    "name": "test",
    "type": "VT_STATIC",
    "is_dsnoop_enabled": false,
    "uri": "/vlans/2",
    "is_voice_enabled": false,
    "status": "VS_PORT_BASED"
  },
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getassociatedrestconfiglets"></a>
## Get Associated REST Configlets

- **Endpoint**: `getRESTListActions`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getRESTListActions`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getassociatedrestconfiglets

This API retrieves the list of REST Configlets associated with a specific device.
It returns only those Configlets that are marked as favorites and are categorized as LIST, which are visible under the Object Explorer section of the Device Snapshot page.
To retrieve the complete list of available Configlets, use the getAllRESTOperations API.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getRESTListActions?apiKey=********&resourceId=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | The identifier of the device on which the operation should be performed. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "operations": [
        {
            "mkey": "octets",
            "subAction": {
                "grid_id": "HPEAruba_authorized_server",
                "rowActions": [
                    {
                        "mkey": "octets",
                        "KEY": "Delete",
                        "NAME": "Delete"
                    }
                ],
                "headerActions": [
                    {
                        "mkey": "octets",
                        "KEY": "Add",
                        "NAME": "Add"
                    }
                ]
            },
            "operationId": 1,
            "operationName": "Authorized Server",
            "fav": true
        },
        {
            "mkey": "id",
            "subAction": {
                "grid_id": "HPEAruba_ports",
                "rowActions": [
                    {
                        "mkey": "id",
                        "KEY": "Edit",
                        "NAME": "Edit"
                    }
                ],
                "headerActions": []
            },
            "operationId": 2,
            "operationName": "Port Properties",
            "fav": true
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrestconfigletshistory"></a>
## Get REST Configlets History

- **Endpoint**: `getRESTConfigletHistory`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfiglets/getRESTConfigletHistory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestconfigletshistory

This API retrieves the execution history of Configlets.
It is primarily used to populate a grid in the UI and therefore includes pagination details in the response.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfiglets/getRESTConfigletHistory?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = restConfigletsHistory<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMRESTConfigletsExecution__OPERATION_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMRESTConfigletsExecution__OPERATION_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMRESTConfigletsExecution__OPERATION_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: OPERATION_NAME, Column Index: NCMRESTConfigletsExecution__OPERATION_NAME, Sortable: Yes, Search: Yes
- Column Value: ACTION, Column Index: NCMRESTConfigletsExecution__ACTION, Sortable: Yes, Search: Yes
- Column Value: API_URL, Column Index: NCMRESTConfigletsExecution__API_URL, Sortable: Yes, Search: Yes
- Column Value: STATUS, Column Index: NCMBulkExecution__STATUS, Sortable: Yes, Search: Yes
- Column Value: START_TIME, Column Index: NCMBulkExecution__START_TIME, Sortable: Yes, Search: No
- Column Value: LOGIN_NAME, Column Index: NCMBulkExecution__LOGIN_NAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "STATUS": "INPROGRESS",
            "START_TIME": "Nov 11, 2025 14:14 PM",
            "API_URL": "/rest/v4/vlans/2",
            "ACTION": "Edit",
            "OPERATION_NAME": "VLAN",
            "REQUEST_TYPE": "PUT",
            "id": 301,
            "LOGIN_NAME": "admin"
        },
        {
            "STATUS": "COMPLETED",
            "START_TIME": "Oct 10, 2025 10:24 AM",
            "API_URL": "/command-api",
            "ACTION": "Execute",
            "OPERATION_NAME": "Command Executor",
            "REQUEST_TYPE": "POST",
            "id": 2,
            "LOGIN_NAME": "admin"
        },
        {
            "STATUS": "COMPLETED",
            "START_TIME": "Oct 10, 2025 09:54 AM",
            "API_URL": "/command-api",
            "ACTION": "Execute",
            "OPERATION_NAME": "Command Executor",
            "REQUEST_TYPE": "POST",
            "id": 1,
            "LOGIN_NAME": "admin"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
