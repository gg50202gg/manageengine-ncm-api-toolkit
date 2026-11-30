# NCM REST API — Config

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/config.html （19 個 API）

## 目錄

- [List All Configurations](#listallconfigurations) — `GET /api/json/ncmconfig/listAllConfigs`
- [Get Device Changes](#getdevicechanges) — `GET /api/json/v2/ncmconfig/getDevChanges`
- [Get Current Configuration Files](#getcurrentconfigurationfiles) — `GET /api/json/ncmconfig/getCurrentConfigFiles`
- [Get Conflict Difference Details](#getconflictdifferencedetails) — `GET /api/json/ncmconfig/getConflictDiffdetails`
- [Get Latest StartupRunning Version](#getlateststartuprunningversion) — `GET /api/json/ncmconfig/getStartupRunningVersion`
- [Get Configuration File Summary](#getconfigurationfilesummary) — `GET /api/json/ncmconfig/getConfigFileSummary`
- [Get Configuration File Details](#getconfigurationfiledetails) — `GET /api/json/ncmconfig/getConfigFileDetails`
- [Execute Configuration Sync Action](#executeconfigurationsyncaction) — `POST /api/json/ncmconfig/exeConfigSyncAction`
- [Add New Draft](#addnewdraft) — `POST /api/json/ncmconfig/exeNewDraft`
- [Delete Draft](#deletedraft) — `POST /api/json/ncmconfig/deleteDraft`
- [Get Version Details](#getversiondetails) — `GET /api/json/ncmconfig/getVersionDetails`
- [Authorize Unauthorize a Configuration Version](#authorizeunauthorizeaconfigurationversion) — `POST /api/json/ncmconfig/exeAuthorize`
- [Set a Config Version as Baseline](#setaconfigversionasbaseline) — `POST /api/json/ncmconfig/exeSetasBaseLine`
- [Get Device Drafts](#getdevicedrafts) — `GET /api/json/ncmconfig/getDevDrafts`
- [Get All Drafts](#getalldrafts) — `GET /api/json/ncmconfig/getAllDrafts`
- [Get Draft Details](#getdraftdetails) — `GET /api/json/ncmconfig/getDraftDetails`
- [Get the configuration diff details with previous version and baseline version](#gettheconfigurationdiffdetailswithpreviousversionandbaselineversion) — `GET /api/json/ncmconfig/getConfigFileVersionDiff`
- [Get only the config version details](#getonlytheconfigversiondetails) — `GET /api/json/ncmconfig/getConfigVersionDetailsOnly`
- [Get only the configuration content](#getonlytheconfigurationcontent) — `GET /api/json/ncmconfig/getConfigFileContentOnly`

<a id="listallconfigurations"></a>
## List All Configurations

- **Endpoint**: `listAllConfigs`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/listAllConfigs`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#listallconfigurations

This API retrieves the complete configuration history, filtered according to the parameters provided. It allows you to view past configuration versions based on file ID, search text, or device group selection.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/listAllConfigs?apiKey=********&DG_ID=101&fileId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| fileId | File Id | long | - | No |
| SEARCH_STRING | Filter all the configurations that contain the search string. | String | - | No |
| DG_ID | ID of the device group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = Changes,DEConfigsList,DEConfigsChangeList,DEConfigsChangeAuthList,DEConfigsChangeUnAuthList,DEAllConfigs<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMVersion__TIMESTAMP<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMVersion__TIMESTAMP<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMVersion__TIMESTAMP","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMVersion__TIMESTAMP, Column Index: NCMVersion__TIMESTAMP, Sortable: Yes, Search: No
- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__VERSION_NO, Column Index: NCMVersion__VERSION_NO, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__CHANGED_BY, Column Index: NCMVersion__CHANGED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMConfigFile__FILE_TYPE, Column Index: NCMConfigFile__FILE_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__CHANGE_TYPE, Column Index: NCMVersion__CHANGE_TYPE, Sortable: Yes, Search: No
- Column Value: NCMVersion__CONFIG_SIZE, Column Index: NCMVersion__CONFIG_SIZE, Sortable: Yes, Search: No
- Column Value: NCMVersion__APPROVED_BY, Column Index: NCMVersion__APPROVED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMVERSION__COMMENTS, Column Index: NCMVERSION__COMMENTS, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__ANNOTATION, Column Index: NCMVersion__ANNOTATION, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "id": 621,
      "cell": [
        621,
        "Nov 07, 2025 09:00 AM",
        "10.5.X.X",
        "10.5.X.X",
        "5",
        "melab",
        "Running",
        1,
        "276.78 KB",
        0,
        "Not Available",
        602,
        305,
        "[NA]",
        "New configuration obtained from device after scheduled backup execution",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicechanges"></a>
## Get Device Changes

- **Endpoint**: `getDevChanges`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmconfig/getDevChanges`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdevicechanges

This API retrieves all configuration change history of all fileType for a specific device.

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmconfig/getDevChanges?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCMDevChangeList,NCMDevChange_RO_List<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMVersion__TIMESTAMP<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMVersion__TIMESTAMP<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMVersion__TIMESTAMP","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: timestamp, Column Index: NCMVersion__TIMESTAMP, Sortable: Yes, Search: No
- Column Value: fileType, Column Index: NCMConfigFile__FILE_TYPE, Sortable: Yes, Search: Yes
- Column Value: versionNo, Column Index: NCMVersion__VERSION_NO, Sortable: Yes, Search: Yes
- Column Value: changedBy, Column Index: NCMVersion__CHANGED_BY, Sortable: Yes, Search: Yes
- Column Value: changeType, Column Index: NCMVersion__CHANGE_TYPE, Sortable: Yes, Search: No
- Column Value: approvedBy, Column Index: NCMVersion__APPROVED_BY, Sortable: Yes, Search: Yes
- Column Value: configSize, Column Index: NCMVersion__CONFIG_SIZE, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "backedupBy": "admin",
            "changedBy": "Not Available",
            "changeType": 1,
            "versionNo": 2,
            "approvedBy": "Not Available",
            "id": 302,
            "configSize": "760.00 Bytes",
            "fileType": "Running",
            "timestamp": "Oct 31, 2025 16:15 PM"
        },
        {
            "backedupBy": "admin",
            "changedBy": "Not Available",
            "changeType": 0,
            "versionNo": 1,
            "approvedBy": "Not Available",
            "id": 301,
            "configSize": "760.00 Bytes",
            "fileType": "Running",
            "timestamp": "Oct 31, 2025 15:47 PM"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcurrentconfigurationfiles"></a>
## Get Current Configuration Files

- **Endpoint**: `getCurrentConfigFiles`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getCurrentConfigFiles`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getcurrentconfigurationfiles

Retrieves only the latest version of configuration files for all devices, across all configuration file types. This API returns the most recently stored configuration for each device.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getCurrentConfigFiles?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEConfigFileList,Configs<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__VERSION_NO, Column Index: NCMVersion__VERSION_NO, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__TIMESTAMP, Column Index: NCMVersion__TIMESTAMP, Sortable: Yes, Search: No
- Column Value: NCMVersion__CHANGED_BY, Column Index: NCMVersion__CHANGED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMConfigFile__FILE_TYPE, Column Index: NCMConfigFile__FILE_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__CHANGE_TYPE, Column Index: NCMVersion__CHANGE_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__APPROVED_BY, Column Index: NCMVersion__APPROVED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMVersion__CONFIG_SIZE, Column Index: NCMVersion__CONFIG_SIZE, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 621,
            "cell": [
                621,
                "10.5.X.X",
                "10.5.X.X",
                " 5",
                "Nov 07, 2025 09:00 AM",
                "melab",
                "Running",
                1,
                "276.78 KB",
                0,
                "Not Available",
                602,
                305,
                "[NA]",
                "New configuration obtained from device after scheduled backup execution",
                ""
            ]
        },
        {
            "id": 613,
            "cell": [
                613,
                "10.5.X.X",
                "10.5.X.X",
                " 2",
                "Nov 06, 2025 09:00 AM",
                "Not Available",
                "Startup",
                1,
                "275.99 KB",
                0,
                "Not Available",
                601,
                305,
                "[NA]",
                "New configuration obtained from device after scheduled backup execution",
                ""
            ]
        },
        {
            "id": 313,
            "cell": [
                313,
                "10.5.X.X",
                "10.5.X.X",
                11,
                "Oct 31, 2025 16:23 PM",
                "Not Available",
                "Running",
                1,
                "761.00 Bytes",
                0,
... (截斷，完整共 70 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconflictdifferencedetails"></a>
## Get Conflict Difference Details

- **Endpoint**: `getConflictDiffdetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConflictDiffdetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconflictdifferencedetails

Fetches Diff Content in Configuration Conflict. Use LEFT_CONFIG_TYPE, LEFT_CONFIG_ID, RIGHT_CONFIG_TYPE, and RIGHT_CONFIG_ID together to retrieve the actual configuration difference. If deviceId or fileId is used instead, diff content will not be available.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConflictDiffdetails?apiKey=********&fileId=601
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | No |
| fileId | Id of the configuration file type.ie Id of running configuration file or startup configuration file or any custom configuration file | long | - | No |
| LEFT_CONFIG_TYPE | Indicates the type of the left-hand configuration. Set to VERSION if the configuration ID refers to a version, or DRAFT if it refers to a draft. | - | ^(DRAFT\|VERSION)$ | No |
| LEFT_CONFIG_ID | The left-hand configuration ID. Based on the config type, this will be either a Version ID or Draft ID. | long | - | No |
| RIGHT_CONFIG_TYPE | Indicates the type of the right-hand configuration. Set to VERSION if the configuration ID refers to a version, or DRAFT if it refers to a draft. | - | ^(DRAFT\|VERSION)$ | No |
| RIGHT_CONFIG_ID | The right-hand configuration ID. Based on the config type, this will be either a Version ID or Draft ID. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "showDiff": true,
  "LEFT_RESOURCE_NAME": "10.5.X.X",
  "RIGHT_RESOURCE_NAME": "10.5.X.X",
  "LEFT_VERSION_NO": "Version 1",
  "RIGHT_VERSION_NO": "Version 11",
  "modifiedCount": "6",
  "addedCount": "0",
  "deletedCount": "0",

  "diffLeft": [
    {
      "rowData": "version 11.3(c)",
      "styleClass": "diffModifiedLine"
    },
    {
      "rowData": " mtu 15001",
      "styleClass": "diffModifiedLine"
    }
  ],

  "diffRight": [
    {
      "rowData": "version 11.6(c)",
      "styleClass": "diffModifiedLine"
    },
    {
      "rowData": " mtu 15002",
      "styleClass": "diffModifiedLine"
    }
  ]
}
```

> Rate limit: 20 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getlateststartuprunningversion"></a>
## Get Latest StartupRunning Version

- **Endpoint**: `getStartupRunningVersion`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getStartupRunningVersion`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getlateststartuprunningversion

This API retrieves the latest Startup and Running configuration version IDs for a specific device.
It indicates whether both configuration types are present in the repository, and returns the respective version numbers if available.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getStartupRunningVersion?apiKey=********&RESOURCEID=333
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource id of the device | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Running": 621,
    "Vlan": 623,
    "Startup": 613,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigurationfilesummary"></a>
## Get Configuration File Summary

- **Endpoint**: `getConfigFileSummary`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConfigFileSummary`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfilesummary

This API retrieves detailed information about a specific configuration file, including the version number, file type (Running or Startup), configuration size, when it was captured, and who performed the backup. It provides a complete summary to help understand the context, source, and revision of the configuration.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConfigFileSummary?apiKey=********&fileId=302&snapType=ConfigFile
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| fileId | Id of the configuration file type.ie Id of running configuration file or startup configuration file or any custom configuration file | long | - | yes |
| snapType | Determines whether snapshot details are included in the response.<br>If snapType is set to ConfigFile, the response includes snapDetails, which contain widget and layout metadata used to display configuration summaries in the UI.<br>If snapType is left empty, snapDetails are excluded, and only the core configuration summary data is returned. | - | ^(ConfigFile)$ | no |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "ConfigSize": "276.78 KB",
  "ChangedBy": "melab",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 07, 2025 09:00 AM",
  "VersionNo": 5,
  "LabelName": "BASELINE",
  "FileFormat": "Text",
  "deviceId": 305,
  "yaxis": "Count",
  "Annotation": "New configuration obtained from device after scheduled backup execution",
  "BASE_LINE_VERSION": 621,
  "FileType": "Running",
  "ChangeType": 1,
  "dataset": [
    {
      "seriesname": "Authorized",
      "data": [
        [
          1762353473637,
          0
        ],
        [
          1762439873637,
          0
        ],
        [
          1762526273637,
          0
        ],
        [
          1762612673637,
          0
        ],
        [
          1762699073637,
          0
        ],
        [
          1762785473637,
          0
        ],
        [
          1762871873637,
          0
        ]
      ],
      "yaxiscolumnorder": [
        0
      ]
    },
    {
      "seriesname": "Unauthorized",
      "data": [
        [
          1762353473637,
          0
        ],
        [
          1762439873637,
... (截斷，完整共 91 行，見 ncm-api-full.json)
```

> Rate limit: 50 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigurationfiledetails"></a>
## Get Configuration File Details

- **Endpoint**: `getConfigFileDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConfigFileDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfiledetails

This API retrieves the complete details of a specific configuration version. It returns metadata such as who backed up the configuration, when it was captured, the configuration size, version number, and the full configuration content, making it useful for audits, compliance reviews, or manual inspection.
If a snapType value is provided, the response will additionally include snapDetails, which contains UI snapshot layout information used for rendering configuration details in the web interface. If snapType is left empty, the response will exclude snapDetails, providing only core configuration data.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConfigFileDetails?apiKey=********&snapType=ConfigChange&versionId=619
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| versionId | ID of the configuration version | long | - | yes |
| NODIFF | Optional flag. Set to true to skip diff comparison results in response. | boolean | - | No |
| snapType | Determines whether snapDetails is included. Set to ConfigFile to include UI snapshot layout data. Leave empty to exclude it. | - | ^(ConfigChange)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "VersionNo": 4,
  "VersionId": 619,
  "FileType": "Running",
  "FileFormat": "Text",
  "ConfigSize": "275.93 KB",
  "CapturedOn": "Nov 06, 2025 16:16 PM",
  "BackedupBy": "admin",
  "ChangedBy": "nfa",
  "Annotation": "Configuration backup taken before script execution",
  "LabelName": "No labels associated with this version",
  "HostName": "CiscoRouter140.manageengine.com",
  "fileId": 602,
  "ChangeType": 1,
  "BASE_LINE_VERSION": 621,
  "Running": 621,
  "Startup": 613,
  "Content": "file content here"
}
```

> Rate limit: 50 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executeconfigurationsyncaction"></a>
## Execute Configuration Sync Action

- **Endpoint**: `exeConfigSyncAction`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfig/exeConfigSyncAction`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#executeconfigurationsyncaction

Copies the device’s current running configuration to the startup configuration, ensuring changes are saved and preventing configuration loss after a reboot or unexpected failure.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/exeConfigSyncAction?apiKey=********&DEVICE_IDS=[305,45001]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_IDS | Resource IDs of the devices whose running configuration needs to be copied to the startup configuration. | JSONArray | - | No |
| DEVICE_GROUP_ID | ID of the device group containing the devices to perform this operation on. | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "SUPPORTED_RESOURCEID_LIST": [
    305
  ],
  "statusMsg": "Configuration synchronization operation has been scheduled successfully",
  "Success for device:": 305,
  "NOT_SUPPORTED_DEVICES_LIST": [],
  "NOT_SUPPORTED_RESOURCEID_LIST": [],
  "FAILED_RESOURCEID_LIST": [],
  "FAILED_DEVICES_LIST": [],
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addnewdraft"></a>
## Add New Draft

- **Endpoint**: `exeNewDraft`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfig/exeNewDraft`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#addnewdraft

Adds a new configuration draft or updates an existing one for a specific device. Drafts allow users to make, review, and test configuration changes before applying them to the live device configuration, helping maintain controlled network updates.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/exeNewDraft?apiKey=********&ANNOTATION=Update%20NTP%20configuration%20for%20device%20security&FILE_CONTENTS=ntp%20server%2010.20.30.40%20prefer&DRAFT_NAME=NTPUpdateDraft&RESOURCEID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DRAFT_ID | Unique identifier of the draft. Required when updating an existing draft. | long | - | No |
| ANNOTATION | Description or remarks explaining the purpose or details of the draft configuration. | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | yes |
| FILE_CONTENTS | The actual configuration content or commands included in the draft. | String | - | yes |
| DRAFT_NAME | Name assigned to the draft. | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| RESOURCEID | Resource ID of the device for which the draft configuration is being created or updated. | long | - | No |
| VERSION_ID | ID of the specific configuration version on which the draft is based. | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "DRAFT_ID": "302",
  "statusMsg": "Draft Running Version 8 Draft updated successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletedraft"></a>
## Delete Draft

- **Endpoint**: `deleteDraft`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfig/deleteDraft`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#deletedraft

Deletes one or more draft configurations

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/deleteDraft?apiKey=********&DRAFT_ID=[302,303]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DRAFT_ID | List of unique IDs of the drafts to be deleted. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Draft has been removed successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getversiondetails"></a>
## Get Version Details

- **Endpoint**: `getVersionDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getVersionDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getversiondetails

Retrieves detailed information about one or more configuration versions of a device. Each version includes metadata such as annotation, timestamp, change type and the user who made the changes, helping track and manage device configuration history

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getVersionDetails?apiKey=********&VERSIONS=[622,616]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VERSION | Single version number to fetch details for a specific configuration version. | long | - | No |
| VERSIONS | Array of version numbers to fetch details for multiple configuration versions at once. | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "versions": [
    {
      "CHANGE_TYPE": 1,
      "versionId": 622,
      "ANNOTATION": "New configuration obtained from device after scheduled backup execution",
      "TIMESTAMP": "Nov 07, 2025 09:00 AM",
      "RESOURCENAME": "10.5.x.x",
      "IS_BASELINE": true,
      "VERSION_NO": 15,
      "FILE_TYPE": "Vlan",
      "RESOURCEID": 305,
      "CHANGED_BY": "Not Available"
    },
    {
      "CHANGE_TYPE": 1,
      "versionId": 616,
      "ANNOTATION": "Configuration stored as a result of manual backup operation.",
      "TIMESTAMP": "Nov 06, 2025 11:45 AM",
      "RESOURCENAME": "10.5.x.x",
      "IS_BASELINE": false,
      "VERSION_NO": 11,
      "FILE_TYPE": "Vlan",
      "RESOURCEID": 305,
      "CHANGED_BY": "Not Available"
    }
  ]
}
```

> Rate limit: 20 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="authorizeunauthorizeaconfigurationversion"></a>
## Authorize Unauthorize a Configuration Version

- **Endpoint**: `exeAuthorize`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfig/exeAuthorize`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#authorizeunauthorizeaconfigurationversion

Authorizes or unauthorizes a specific configuration version for a device. This API helps validate changes by marking a configuration as approved (authorized) or rejected (unauthorized), supporting controlled network configuration management.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/exeAuthorize?apiKey=********&VERSION_ID=[616]&AUTHORIZE_CHANGES=false&MESSAGE_BOX=Unauthorized%20change%20detected
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VERSION_ID | List of configuration version IDs to be authorized or unauthorized. | JSONArray | - | No |
| AUTHORIZE_CHANGES | Specify whether to authorize (true) or unauthorize (false) the changes. | boolean | - | No |
| MESSAGE_BOX | Message or note to include while authorizing or unauthorizing the configuration | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "noLabel": true,
  "ConfigSize": "809.00 Bytes",
  "ChangedBy": "Not Available",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 06, 2025 11:45 AM",
  "VersionNo": 11,
  "LabelName": "No labels associated with this version",
  "Vlan": 623,
  "FileFormat": "Text",
  "Annotation": "Configuration stored as a result of manual backup operation.",
  "BASE_LINE_VERSION": 622,
  "versionId": 616,
  "statusMsg": "Authorized",
  "FileType": "Vlan",
  "ChangeType": 0,
  "Content": "nnVirtual LAN ID:  1 (IEEE 802.1Q Encapsulation)nn   vLAN Trunk Interface:   GigabitEthernet0/1nn   Protocols Configured:<configuraion content> Transmitted:nnGigabitEthernet0/1.1 (10)nn   0 packets, 0 bytes inputn   0 packets, 0 bytes outputn",
  "Running": 621,
  "Startup": 613,
  "HostName": "10.5.x.x",
  "isSuccess": true,
  "fileId": 603
}</configuraion>
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="setaconfigversionasbaseline"></a>
## Set a Config Version as Baseline

- **Endpoint**: `exeSetasBaseLine`
- **Method**: `POST`
- **Path**: `/api/json/ncmconfig/exeSetasBaseLine`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#setaconfigversionasbaseline

Marks a specific configuration version as the baseline version for a device. Baseline versions serve as reference points for future comparisons, helping track changes and maintain network consistency.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/exeSetasBaseLine?apiKey=********&VERSION_ID=616&SET_AS_BASELINE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VERSION_ID | ID of the configuration version to set as baseline. | long | - | yes |
| SET_AS_BASELINE | Specify whether this version should be set as baseline. It should be provided as 'true' mandatorily | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
  "ConfigSize": "809.00 Bytes",
  "ChangedBy": "Not Available",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 06, 2025 11:45 AM",
  "VersionNo": 11,
  "LabelName": "BASELINE",
  "Vlan": 623,
  "FileFormat": "Text",
  "Annotation": "Configuration stored as a result of manual backup operation.",
  "BASE_LINE_VERSION": 616,
  "versionId": 616,
  "statusMsg": "BASELINE label has been associated successfully with the selected version no: 11",
  "FileType": "Vlan",
  "ChangeType": 0,
  "Content": "nnVirtual LAN ID:  1 (IEEE 802.1Q Encapsulation)nn   vLAN Trunk Interface:   GigabitEthernet0/1nn   Protocols Configured:<configuraion content> Transmitted:nnGigabitEthernet0/1.1 (10)nn   0 packets, 0 bytes inputn   0 packets, 0 bytes outputn",
  "Running": 621,
  "Startup": 613,
  "HostName": "10.5.x.x",
  "isSuccess": true,
  "fileId": 603,
  "BaseLine": 1
}</configuraion>
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicedrafts"></a>
## Get Device Drafts

- **Endpoint**: `getDevDrafts`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getDevDrafts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdevicedrafts

Retrieves all draft configurations associated with a specific device. Drafts allow users to make, review, and test configuration changes before applying them to the live device configuration.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getDevDrafts?apiKey=********&RESOURCEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Unique ID of the device for which drafts are to be fetched. | long | - | yes |
| jqgrid_id | jqgrid_id = DEDevDrafts<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__DRAFT_NAME, Column Index: NCMDraft__DRAFT_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__OWNER_NAME, Column Index: NCMDraft__OWNER_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__MODIFIED_TIME, Column Index: NCMDraft__MODIFIED_TIME, Sortable: Yes, Search: No
- Column Value: NCMVersion__VERSION_NO, Column Index: NCMVersion__VERSION_NO, Sortable: Yes, Search: Yes
- Column Value: NCMConfigFile__FILE_TYPE, Column Index: NCMConfigFile__FILE_TYPE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "id": 302,
      "cell": [
        302,
        "CiscoRouter.xx.com",
        "10.5.X.X",
        "Running Version 8 Draft",
        "admin",
        "Nov 13, 2025 11:57 AM",
        "Version 2",
        "Running",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getalldrafts"></a>
## Get All Drafts

- **Endpoint**: `getAllDrafts`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getAllDrafts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getalldrafts

Provides the list of all drafts available

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getAllDrafts?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = Drafts,DEDraftList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__DRAFT_NAME, Column Index: NCMDraft__DRAFT_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__OWNER_NAME, Column Index: NCMDraft__OWNER_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMDraft__MODIFIED_TIME, Column Index: NCMDraft__MODIFIED_TIME, Sortable: Yes, Search: No
- Column Value: NCMVersion__VERSION_NO, Column Index: NCMVersion__VERSION_NO, Sortable: Yes, Search: Yes
- Column Value: NCMConfigFile__FILE_TYPE, Column Index: NCMConfigFile__FILE_TYPE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "4",
  "page": 1,
  "rows": [
    {
      "id": 1,
      "cell": [
        1,
        "10.5.X.X",
        "10.5.X.X",
        "Draft001",
        "admin",
        "Oct 31, 2025 16:24 PM",
        "Version 6",
        "Running",
        ""
      ]
    },
    {
      "id": 2,
      "cell": [
        2,
        "10.5.X.X",
        "10.5.X.X",
        "Draft002",
        "admin",
        "Oct 31, 2025 16:24 PM",
        "Version 3",
        "Running",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdraftdetails"></a>
## Get Draft Details

- **Endpoint**: `getDraftDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getDraftDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdraftdetails

Fetches detailed information about a specific draft configuration, including its differences from the base version, associated device, file contents, and snapshot metadata. Useful for reviewing, validating, or comparing draft changes before applying them.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getDraftDetails?apiKey=********&DRAFT_ID=2&snapType=ConfigDraft
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DRAFT_ID | Unique ID of the draft whose details are to be fetched. | long | - | yes |
| snapType | Provide the snapshot as "ConfigDraft" to get snapshot metadata | - | ^(ConfigDraft)$ | No |

**範例回應** (HTTP 200)

```json
{
  "draftId": 2,
  "baseVersionDiff": {
    "modifiedCount": "0",
    "RIGHT_RESOURCE_NAME": "10.5.X.X",
    "RIGHT_VERSION_NO": "Draft002",
    "LEFT_FILE_TYPE": "Running",
    "addedCount": "0",
    "LEFT_RESOURCE_NAME": "10.5.X.X",
    "LEFT_CONFIG_ID": "305",
    "RIGHT_CONFIG_ID": "2",
    "deltedCount": "0",
    "LEFT_VERSION_NO": "Version 3",
    "LEFT_CONFIG_TYPE": "VERSION",
    "RIGHT_CONFIG_TYPE": "DRAFT",
    "RIGHT_FILE_TYPE": "Draft"
  },
  "isDwdAllowed": false,
  "FILETYPE": "Running",
  "Annotation": "Running Version 3",
  "modifiedOn": "Oct 31, 2025 04:24 PM",
  "versionId": 305,
  "ownerName": "admin",
  "snapDetails": {
    "snapList": [
      {
        "indexCount": 0,
        "ondemandWidget": false,
        "refresh": false,
        "type": "DraftSummary",
        "sizex": 10,
        "expand": false,
        "apiurl": "/client/api/json/ncmconfig/getDraftDetails",
        "rowNum": 1,
        "parameter": "DRAFT_ID",
        "isEnabled": true,
        "colNum": 1,
        "name": "ncm.configdraft.summary",
        "header": false,
        "id": 401,
        "snapid": 401,
        "expandtime": false,
        "parameters": [],
        "sizey": 12,
        "timeSelection": false,
        "desc": "webclient.snapshot.name.Draft.Summary"
      }
    ],
    "snapshotID": "31",
    "snapshotDesc": "snapshot.desc.configdraft",
    "snapshotName": "ConfigDraft",
    "tabs": {
      "tabs": [],
      "tabWidgets": {}
    },
    "timeSelectionNeeded": false,
    "yScale": 25,
    "maxColumns": 10
  },
  "RESOURCENAME": "10.5.X.X",
... (截斷，完整共 66 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="gettheconfigurationdiffdetailswithpreviousversionandbaselineversion"></a>
## Get the configuration diff details with previous version and baseline version

- **Endpoint**: `getConfigFileVersionDiff`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConfigFileVersionDiff`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#gettheconfigurationdiffdetailswithpreviousversionandbaselineversion

This API retrieves only the configuration diff summary for a specific version, comparing it with its baseline version and previous version. It is designed to provide only change-related information such as added, modified, and deleted counts.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConfigFileVersionDiff?apiKey=********&versionId=619
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| versionId | ID of the configuration version | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "baselineDiff": {
        "modifiedCount": "4",
        "RIGHT_RESOURCE_NAME": "10.10.X.X",
        "RIGHT_VERSION_NO": "Version 3",
        "LEFT_FILE_TYPE": "Running",
        "addedCount": "2",
        "LEFT_RESOURCE_NAME": "10.10.X.X",
        "LEFT_CONFIG_ID": "601",
        "RIGHT_CONFIG_ID": "603",
        "deltedCount": "1",
        "LEFT_VERSION_NO": "Version 1",
        "LEFT_CONFIG_TYPE": "VERSION",
        "RIGHT_CONFIG_TYPE": "VERSION",
        "RIGHT_FILE_TYPE": "Running"
    },
    "prevDiff": {
        "modifiedCount": "0",
        "RIGHT_RESOURCE_NAME": "10.10.X.X",
        "RIGHT_VERSION_NO": "Version 3",
        "LEFT_FILE_TYPE": "Running",
        "addedCount": "3",
        "LEFT_RESOURCE_NAME": "10.10.X.X",
        "LEFT_CONFIG_ID": "602",
        "RIGHT_CONFIG_ID": "603",
        "deltedCount": "0",
        "LEFT_VERSION_NO": "Version 2",
        "LEFT_CONFIG_TYPE": "VERSION",
        "RIGHT_CONFIG_TYPE": "VERSION",
        "RIGHT_FILE_TYPE": "Running"
    }
}
```

> Rate limit: 50 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getonlytheconfigversiondetails"></a>
## Get only the config version details

- **Endpoint**: `getConfigVersionDetailsOnly`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConfigVersionDetailsOnly`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigversiondetails

This API retrieves the current metadata of a configuration version for the Edit Config Properties screen and pre-populates the form fields with the existing values, including Annotation and ChangedBy, before the user updates them.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConfigVersionDetailsOnly?apiKey=********&versionId=619
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| versionId | ID of the configuration version | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "ConfigSize": "1.01 KB",
    "ChangedBy": "Not Available",
    "BackedupBy": "admin",
    "CapturedOn": "Nov 11, 2026 15:00 PM",
    "VersionNo": 1,
    "LabelName": "BASELINE",
    "FileFormat": "Text",
    "Annotation": "Configuration stored as a result of manual backup operation.",
    "BASE_LINE_VERSION": 2,
    "versionId": 2,
    "FileType": "Running",
    "ChangeType": 0,
    "Running": 2,
    "Startup": 1,
    "HostName": "10.10.X.X",
    "fileId": 2,
    "BaseLine": 1
}
```

> Rate limit: 50 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getonlytheconfigurationcontent"></a>
## Get only the configuration content

- **Endpoint**: `getConfigFileContentOnly`
- **Method**: `GET`
- **Path**: `/api/json/ncmconfig/getConfigFileContentOnly`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigurationcontent

When trying to upload a configuration via label, this API is used to fetch the actual configuration content of the selected label in read-only mode so the user can preview what will be uploaded before confirming.

**範例 URL**

```
http://localhost:8060/api/json/ncmconfig/getConfigFileContentOnly?apiKey=********&versionId=619
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| versionId | ID of the configuration version | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Content": "file content here",
    "FileFormat": "Text"
}
```

> Rate limit: 50 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
