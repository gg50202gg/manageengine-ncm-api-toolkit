# NCM REST API — EOL

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html （14 個 API）

## 目錄

- [Start EOL Data Sync Process](#starteoldatasyncprocess) — `POST /api/json/ncmeol/startEolDataSyncProcess`
- [Get EOL Last Updated Details](#geteollastupdateddetails) — `GET /api/json/ncmeol/getEolLastUpdatedDetails`
- [Set EOL Periodic Update Time](#seteolperiodicupdatetime) — `POST /api/json/ncmeol/setEolPeriodicUpdateTime`
- [Get EOL Filter Details](#geteolfilterdetails) — `GET /api/json/ncmeol/getEolFilterDetails`
- [Get EOL Details](#geteoldetails) — `GET /api/json/ncmeol/getEolDetails`
- [Get EOL Dashboard Status](#geteoldashboardstatus) — `GET /api/json/ncmeol/getEolDashboardStats`
- [Get EOL Summary](#geteolsummary) — `GET /api/json/ncmeol/getEolSummary`
- [Get Upcoming EOL Devices](#getupcomingeoldevices) — `GET /api/json/ncmeol/getUpcomingEolDevices`
- [Get Recently Expired EOL Devices](#getrecentlyexpiredeoldevices) — `GET /api/json/ncmeol/getRecentlyExpiredEolDevices`
- [Get Replacement Available EOL devices](#getreplacementavailableeoldevices) — `GET /api/json/ncmeol/getReplacementAvailableEolDevices`
- [Get EOL UnVerified Models](#geteolunverifiedmodels) — `GET /api/json/ncmeol/getEolUnVerifiedModels`
- [Get Vendor Based EOL Supported Vendors](#getvendorbasedeolsupportedvendors) — `GET /api/json/ncmeol/getVendorBasedEolSupportedVendors`
- [Get Vendor Based EOL Grid Data](#getvendorbasedeolgriddata) — `GET /api/json/ncmeol/getVendorBasedEolGridData`
- [Get Vendor Based EOL Col Data](#getvendorbasedeolcoldata) — `GET /api/json/ncmeol/getVendorBasedEolColData`

<a id="starteoldatasyncprocess"></a>
## Start EOL Data Sync Process

- **Endpoint**: `startEolDataSyncProcess`
- **Method**: `POST`
- **Path**: `/api/json/ncmeol/startEolDataSyncProcess`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#starteoldatasyncprocess

Starts the EOL data synchronization process.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/startEolDataSyncProcess?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "msg": "EOL database update in progress...",
    "showMsg": true,
    "isSuccess": true,
    "status": ""
}
```

> Rate limit: 5 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteollastupdateddetails"></a>
## Get EOL Last Updated Details

- **Endpoint**: `getEolLastUpdatedDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolLastUpdatedDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteollastupdateddetails

Retrieves the details of the last EOL data update.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolLastUpdatedDetails?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "nextUpdateTime_monthDay": "Nov 03, 2026",
    "statusMsg": "EOL database update in progress...",
    "stratusConnFailure": "false",
    "lastUpdateStatus": "INPROGRESS",
    "nextUpdateTime_time": "03:00:00",
    "isSyncDisabled": false,
    "lastUpdateTime": "Nov 14, 2025 15:29:30",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="seteolperiodicupdatetime"></a>
## Set EOL Periodic Update Time

- **Endpoint**: `setEolPeriodicUpdateTime`
- **Method**: `POST`
- **Path**: `/api/json/ncmeol/setEolPeriodicUpdateTime`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#seteolperiodicupdatetime

Sets the periodic update time for EOL data synchronization.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/setEolPeriodicUpdateTime?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| newTime | Specifies the new time value for updating the EOL periodic synchronization schedule. | - | ^([01][0-9]\|2[0-3]):([0-5][0-9]):([0-5][0-9])$ | yes |

**範例回應** (HTTP 200)

```json
{"nextScheduleTime":"Nov 03, 2026 03:00:00","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteolfilterdetails"></a>
## Get EOL Filter Details

- **Endpoint**: `getEolFilterDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolFilterDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolfilterdetails

Retrieves the EOL filter details.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolFilterDetails?apiKey=********&DG_ID=1&eolStatus=EXPIRED&eolMatchType=MODEL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Specifies the device group ID (DG_ID) used to identify the device group. | long | - | No |
| eolStatus | Specifies the EOL status of the device or model. | - | ^((?:(ACTIVE\|ANNOUNCED\|SALE_DISCONTINUED\|EXPIRED\|UNVERIFIED)(,(?!2)(ANNOUNCED\|SALE_DISCONTINUED\|EXPIRED)){0,2}))$ | yes |
| eolFilters | Specifies the filter criteria used to retrieve EOL data. | JSONObject | - | No |
| isVendorBased | Specifies whether to retrieve EOL data based on the vendor. | boolean | - | No |
| vendor | Specifies the vendor name used to filter EOL data. | - | ^([p{L}p{N}+_s()-])+$ | No |
| eolMatchType | Specifies the matching criteria used to filter EOL records. | - | ^(SOFTWARE\|MODEL)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": [
        {
            "name": "Vendor",
            "options": [],
            "id": "Vendor",
            "filterType": "multiSelect",
            "apiParam": "vendor_name"
        },
        {
            "name": "Device Template",
            "options": [],
            "id": "DeviceTemplate",
            "filterType": "multiSelect",
            "apiParam": "dt_name"
        },
        {
            "name": "Series",
            "options": [],
            "id": "Series",
            "filterType": "multiSelect",
            "apiParam": "series"
        },
        {
            "name": "Model",
            "options": [],
            "id": "Model",
            "filterType": "multiSelect",
            "apiParam": "model"
        },
        {
            "name": "End Of Sale Date",
            "options": [
                {
                    "name": "Today",
                    "value": "TODAY"
                },
                {
                    "name": "Yesterday",
                    "value": "YESTERDAY"
                },
                {
                    "name": "Last 7 days",
                    "value": "LAST_7_DAYS"
                },
                {
                    "name": "Last 30 days",
                    "value": "LAST_30_DAYS"
                },
                {
                    "name": "Last 60 days",
                    "value": "LAST_60_DAYS"
                },
                {
                    "name": "Last 90 days",
                    "value": "LAST_90_DAYS"
                },
                {
                    "name": "Last 365 Days",
                    "value": "LAST_365_DAYS"
... (截斷，完整共 169 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteoldetails"></a>
## Get EOL Details

- **Endpoint**: `getEolDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteoldetails

Retrieves the EOL details.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolDetails?apiKey=********&DG_ID=1&eolStatus=EXPIRED
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| eolStatus | Specifies the EOL status used to filter devices or models. | - | ^(ACTIVE\|ANNOUNCED\|SALE_DISCONTINUED\|EXPIRED\|UNVERIFIED)$ | yes |
| DG_ID | Specifies the device group ID used to filter EOL data based on the selected device group. | long | - | No |
| eolFilters | Specifies the EOL filter criteria used to retrieve the matching device or model details. | JSONObject | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_EolExpiredDevicesGrid,NCM_EolAnnouncedDevicesGrid,NCM_EolSaleDiscontinuedDevicesGrid,NCM_EolUnVerifiedModelsGrid,NCM_EolActiveDevicesGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: HostName, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: Vendor, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DeviceTemplate, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: Series, Column Index: NCMResource__SERIES, Sortable: No, Search: Yes
- Column Value: Model, Column Index: NCMResource__MODEL, Sortable: No, Search: Yes
- Column Value: EndOfSale, Column Index: NCMEoldata__EndOfSaleDate, Sortable: Yes, Search: No
- Column Value: LastDateOfSupport, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: No
- Column Value: ReplacementProduct, Column Index: NCMEolMigrationProduct__MigrationProductName, Sortable: No, Search: Yes
- Column Value: ProbeName, Column Index: ProbeName, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "16",
    "rows": [
        {
            "Series": "[NA]",
            "DeviceTemplate": "FortiGate Firewall Version 6",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "2",
            "Vendor": "Fortinet",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
            "DeviceTemplate": "HPE ArubaOS Switch",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "3",
            "Vendor": "HPE",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
            "DeviceTemplate": "Juniper E-Series Router",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "4",
            "Vendor": "Juniper",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
            "DeviceTemplate": "FortiGate Firewall",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "302",
            "Vendor": "Fortinet",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
            "DeviceTemplate": "HPE Procurve Switch",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "303",
            "Vendor": "HPE",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
            "DeviceTemplate": "HPE Procurve Switch",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "304",
            "Vendor": "HPE",
            "HostName": "10.5.X.X"
        },
        {
            "Series": "[NA]",
... (截斷，完整共 150 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteoldashboardstatus"></a>
## Get EOL Dashboard Status

- **Endpoint**: `getEolDashboardStats`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolDashboardStats`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteoldashboardstatus

Retrieves the EOL dashboard statistics.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolDashboardStats?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": {
        "REPLACEMENT_AVAIL_COUNT": 0,
        "UNVERIFIED": 16,
        "totalDevices": 16,
        "REPLACEMENT_NOT_AVAIL_COUNT": 16,
        "NOTACTIVE": 16,
        "VERIFIED": 0
    },
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteolsummary"></a>
## Get EOL Summary

- **Endpoint**: `getEolSummary`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolSummary`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolsummary

Retrieves the EOL summary details.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolSummary?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": {
        "Juniper": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
                "count": 0
            },
            "expired": {
                "displayName": "Expired",
                "sortOrder": 1,
                "count": 0
            },
            "unverified": {
                "displayName": "Unverified",
                "sortOrder": 4,
                "count": 1
            },
            "active": {
                "displayName": "Active",
                "sortOrder": 5,
                "count": 0
            },
            "sale_discontinued": {
                "displayName": "Sale Discontinued",
                "sortOrder": 2,
                "count": 0
            }
        },
        "HP": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
                "count": 0
            },
            "expired": {
                "displayName": "Expired",
                "sortOrder": 1,
                "count": 0
            },
            "unverified": {
                "displayName": "Unverified",
                "sortOrder": 4,
                "count": 4
            },
            "active": {
                "displayName": "Active",
                "sortOrder": 5,
                "count": 0
            },
            "sale_discontinued": {
                "displayName": "Sale Discontinued",
                "sortOrder": 2,
                "count": 0
            }
        },
        "Cisco": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
... (截斷，完整共 221 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getupcomingeoldevices"></a>
## Get Upcoming EOL Devices

- **Endpoint**: `getUpcomingEolDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getUpcomingEolDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getupcomingeoldevices

Retrieves the list of devices with upcoming EOL dates.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getUpcomingEolDevices?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": {
        "upcomingEolDevices": [
            {
                "totalDevices": "2",
                "daysUntilEol": "58",
                "vendor": "Arista",
                "model": "DCS-7050SX3-48C8-F",
                "category": "Switch",
                "lastDateOfSupport": "2026-12-31"
            }
        ],
        "vendor": {
            "Arista": {
                "within_9_to_12_months": {
                    "displayName": "9 to 12 months",
                    "sortOrder": 4,
                    "count": 0
                },
                "within_6_to_9_months": {
                    "displayName": "6 to 9 months",
                    "sortOrder": 3,
                    "count": 0
                },
                "within_3_to_6_months": {
                    "displayName": "3 to 6 months",
                    "sortOrder": 2,
                    "count": 0
                },
                "within_3_months": {
                    "displayName": "Within 3 months",
                    "sortOrder": 1,
                    "count": 2
                }
            }
        },
        "category": {
            "Switch": {
                "within_9_to_12_months": {
                    "displayName": "9 to 12 months",
                    "sortOrder": 4,
                    "count": 0
                },
                "within_6_to_9_months": {
                    "displayName": "6 to 9 months",
                    "sortOrder": 3,
                    "count": 0
                },
                "within_3_to_6_months": {
                    "displayName": "3 to 6 months",
                    "sortOrder": 2,
                    "count": 0
                },
                "within_3_months": {
                    "displayName": "Within 3 months",
                    "sortOrder": 1,
                    "count": 2
                }
            }
        }
... (截斷，完整共 63 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrecentlyexpiredeoldevices"></a>
## Get Recently Expired EOL Devices

- **Endpoint**: `getRecentlyExpiredEolDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getRecentlyExpiredEolDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getrecentlyexpiredeoldevices

Retrieves the list of devices that have recently reached their End-of-Life (EOL) date.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getRecentlyExpiredEolDevices?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_EolRecentlyExpiredDevicesGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: HostName, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: Vendor, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: Model, Column Index: NCMResource__MODEL, Sortable: No, Search: Yes
- Column Value: LastDateOfSupport, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: No
- Column Value: ProbeName, Column Index: ProbeName, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "rows": [
        {
            "Model": "CISCO2951/K9",
            "LastDateOfSupport": "31-DEC-2022",
            "IpAddress": "10.5.X.X",
            "id": "1208",
            "Vendor": "Cisco",
            "HostName": "ncm-tools"
        },
        {
            "Model": "Fortigate-51B",
            "LastDateOfSupport": "31-DEC-2019",
            "IpAddress": "10.5.X.X",
            "id": "1209",
            "Vendor": "Fortinet",
            "HostName": "10.5.X.X"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getreplacementavailableeoldevices"></a>
## Get Replacement Available EOL devices

- **Endpoint**: `getReplacementAvailableEolDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getReplacementAvailableEolDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getreplacementavailableeoldevices

Retrieves the list of EOL devices for which replacement models are available.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getReplacementAvailableEolDevices?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_EolReplacementAvailableDevicesGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: HostName, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: Vendor, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DeviceTemplate, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: Model, Column Index: NCMResource__MODEL, Sortable: No, Search: Yes
- Column Value: LastDateOfSupport, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: No
- Column Value: ReplacementProduct, Column Index: NCMEolMigrationProduct__MigrationProductName, Sortable: No, Search: Yes
- Column Value: ProbeName, Column Index: ProbeName, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "rows": [
        {
            "ReplacementProduct": "DCS-7050SX3-48C8C",
            "DeviceTemplate": "Arista Data Center Switch",
            "Model": "DCS-7050SX3-48C8-F",
            "LastDateOfSupport": "31-DEC-2031",
            "IpAddress": "10.5.X.X",
            "id": "1205",
            "Vendor": "Arista",
            "HostName": "10.5.X.X",
            "eolid": 122157
        },
        {
            "ReplacementProduct": "DCS-7050SX3-48C8C",
            "DeviceTemplate": "Arista Data Center Switch",
            "Model": "DCS-7050SX3-48C8-F",
            "LastDateOfSupport": "31-DEC-2031",
            "IpAddress": "10.5.X.X",
            "id": "1206",
            "Vendor": "Arista",
            "HostName": "10.5.X.X",
            "eolid": 122157
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="geteolunverifiedmodels"></a>
## Get EOL UnVerified Models

- **Endpoint**: `getEolUnVerifiedModels`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getEolUnVerifiedModels`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolunverifiedmodels

Retrieves the list of EOL models that have not been verified.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getEolUnVerifiedModels?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_EolUnVerifiedModelsDashGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: HostName, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: Vendor, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DeviceTemplate, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: Model, Column Index: NCMResource__MODEL, Sortable: No, Search: Yes
- Column Value: ProbeName, Column Index: ProbeName, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "rows": [
        {
            "DeviceTemplate": "Arista Data Center Switch",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "1207",
            "Vendor": "Arista",
            "HostName": "10.5.X.X"
        },
        {
            "DeviceTemplate": "Cisco IOS Router",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "1210",
            "Vendor": "Cisco",
            "HostName": "Cisco131.itom.local"
        },
        {
            "DeviceTemplate": "HPE Procurve Switch",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "id": "1211",
            "Vendor": "HPE",
            "HostName": "HPswitc"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getvendorbasedeolsupportedvendors"></a>
## Get Vendor Based EOL Supported Vendors

- **Endpoint**: `getVendorBasedEolSupportedVendors`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getVendorBasedEolSupportedVendors`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolsupportedvendors

Retrieves the list of vendors supported for vendor-based EOL data.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolSupportedVendors?apiKey=********&eolMatchType=MODEL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| eolMatchType | Specifies the type of matching criteria to be applied when filtering EOL records. | - | ^(SOFTWARE\|MODEL)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "isEolSupportedVendorPresent": true,
    "vendorList": [
        "Arista",
        "Cisco",
        "Fortinet"
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getvendorbasedeolgriddata"></a>
## Get Vendor Based EOL Grid Data

- **Endpoint**: `getVendorBasedEolGridData`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getVendorBasedEolGridData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolgriddata

Retrieves the vendor-based EOL grid data.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolGridData?apiKey=********&DG_ID=1&vendor=Arista&eolStatus=EXPIRED&eolMatchType=MODEL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| vendor | Specifies the vendor name used to retrieve vendor-specific EOL details. | - | ^([p{L}p{N}+_s()-])+$ | yes |
| eolStatus | Specifies the EOL status used to filter vendor-specific EOL records. | - | ^((?:(ACTIVE\|ANNOUNCED\|SALE_DISCONTINUED\|EXPIRED\|UNVERIFIED)(,(?!2)(ANNOUNCED\|SALE_DISCONTINUED\|EXPIRED)){0,2}))$ | yes |
| DG_ID | Specifies the device group ID used to retrieve vendor-based EOL details for the selected device group. | long | - | yes |
| eolFilters | Specifies the EOL filter criteria used to retrieve vendor-based EOL details. | JSONObject | - | No |
| eolMatchType | Specifies the matching type used to filter EOL records based on the selected criteria. | - | ^(SOFTWARE\|MODEL)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "ReplacementProduct": "NA",
            "LastDateOfSupport": "31-DEC-2022",
            "SecurityVulnerabilitySupport": "08-DEC-2020",
            "Vendor": "Cisco",
            "EndOfSale": "09-DEC-2017",
            "RoutineFailureAnalysis": "09-DEC-2018",
            "Series": "C2951",
            "ServiceContractRenewal": "09-MAR-2022",
            "DeviceTemplate": "Cisco IOS Router",
            "Model": "CISCO2951/K9",
            "ExternalAnnouncement": "09-SEP-2016",
            "SoftwareMaintenance": "09-DEC-2020",
            "IpAddress": "10.5.X.X",
            "id": "1208",
            "HostName": "ncm-tools",
            "ServiceContractAttach": "09-DEC-2018"
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getvendorbasedeolcoldata"></a>
## Get Vendor Based EOL Col Data

- **Endpoint**: `getVendorBasedEolColData`
- **Method**: `GET`
- **Path**: `/api/json/ncmeol/getVendorBasedEolColData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolcoldata

Retrieves the vendor-based EOL column data.

**範例 URL**

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolColData?apiKey=********&vendor=Arista&eolMatchType=MODEL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| vendor | Specifies the vendor name used to filter and retrieve vendor-specific EOL records. | - | ^([p{L}p{N}+_s()-])+$ | yes |
| eolMatchType | Specifies the type of matching condition applied when filtering EOL records. | - | ^(SOFTWARE\|MODEL)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "colModelList": [
        {
            "formatter": "redirectToDeviceSnapshotFormatter",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "HostName",
            "hidedlg": false,
            "width": 150,
            "index": "HostName",
            "label": "Host Name",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "redirectToDeviceSnapshotFormatter",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "IpAddress",
            "hidedlg": false,
            "width": 150,
            "index": "IpAddress",
            "label": "IP Address",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "DeviceTemplate",
            "hidedlg": false,
            "width": 250,
            "index": "DeviceTemplate",
            "label": "Device Template",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "Series",
            "hidedlg": false,
            "width": 150,
            "index": "Series",
            "label": "Series",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "Model",
... (截斷，完整共 209 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
