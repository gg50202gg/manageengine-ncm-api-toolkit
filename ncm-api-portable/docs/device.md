# NCM REST API — Device

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html （58 個 API）

## 目錄

- [Get Unmanaged Devices](#getunmanageddevices) — `GET /api/json/v2/ncmdevice/getUnManagedDevices`
- [List All Devices](#listalldevices) — `GET /api/json/ncmdevice/listAllDevices` ⚠️Deprecated
- [List All Devices V2](#listalldevicesv2) — `GET /api/json/v2/ncmdevice/listAllDevices`
- [Device Summary](#devicesummary) — `GET /api/json/ncmdevice/devSummary`
- [Get Device Summary For ResourceID](#getdevicesummaryforresourceid) — `GET /api/json/ncmdevice/getDevSummaryforResId`
- [Update Device System Information](#updatedevicesysteminformation) — `POST /api/json/ncmdevice/updateDevSysInfo`
- [Get Device Configlets History](#getdeviceconfigletshistory) — `GET /api/json/ncmdevice/getDevConfiglets`
- [Get Device Security Report](#getdevicesecurityreport) — `POST /api/json/ncmdevice/getDevReport`
- [Add Device Group](#adddevicegroup) — `POST /api/json/ncmdevice/addDeviceGroup`
- [Update Device Group](#updatedevicegroup) — `POST /api/json/ncmdevice/addDeviceGroup`
- [Get Device Group List](#getdevicegrouplist) — `GET /api/json/ncmdevice/getDeviceGroupsList`
- [List Device Group Details](#listdevicegroupdetails) — `GET /api/json/ncmdevice/listDeviceGroupDetails`
- [BackUp Status](#backupstatus) — `GET /api/json/ncmdevice/backupStatus`
- [Manage Device](#managedevice) — `POST /api/json/ncmdevice/manage`
- [Unmanage Device](#unmanagedevice) — `POST /api/json/ncmdevice/unmanage`
- [EOL Data Not Available](#eoldatanotavailable) — `GET /api/json/ncmdevice/eolDataNotAvailable`
- [EOL Devices](#eoldevices) — `GET /api/json/ncmdevice/eolDevices`
- [EOL Announced Devices](#eolannounceddevices) — `GET /api/json/ncmdevice/eolAnnouncedDevices`
- [Update DNS](#updatedns) — `POST /api/json/ncmdevice/updateDNS`
- [Device Group Add Prerender](#devicegroupaddprerender) — `GET /api/json/ncmdevice/deviceGroupEditPreRender`
- [Device Group Edit Prerender](#devicegroupeditprerender) — `GET /api/json/ncmdevice/deviceGroupEditPreRender`
- [Is Private Device Group](#isprivatedevicegroup) — `GET /api/json/ncmdevice/isPrivateDeviceGroup`
- [Get Resources For Groups](#getresourcesforgroups) — `GET /api/json/ncmdevice/getResourcesForGroups`
- [Get Cisco Inventory](#getciscoinventory) — `GET /api/json/ncmdevice/getCiscoInventory`
- [Upload Configuration Devices Prerender](#uploadconfigurationdevicesprerender) — `GET /api/json/ncmdevice/uploadConfigDevicesPrerender`
- [Upload Configuration Devices](#uploadconfigurationdevices) — `POST /api/json/ncmdevice/uploadConfigDevices`
- [Upload Configuration Prerender By DraftID](#uploadconfigurationprerenderbydraftid) — `GET /api/json/ncmdevice/uploadConfigPreRenders`
- [Upload Configuration Prerender By VersionID](#uploadconfigurationprerenderbyversionid) — `GET /api/json/ncmdevice/uploadConfigPreRenders`
- [Device Templates](#devicetemplates) — `GET /api/json/v2/ncmdevice/deviceTemplates`
- [Multi Configuration Templates](#multiconfigurationtemplates) — `GET /api/json/v2/ncmdevice/multiConfigTemplates`
- [Shared Device Templates](#shareddevicetemplates) — `GET /api/json/ncmdevice/sharedDeviceTemplates`
- [Is IPAddress Available](#isipaddressavailable) — `GET /api/json/ncmdevice/isIPAvailable`
- [Configuration Conflicts](#configurationconflicts) — `GET /api/json/ncmdevice/configConflicts`
- [Configuration No Conflicts](#configurationnoconflicts) — `GET /api/json/ncmdevice/configNoConflicts`
- [Configuration Not Backed Up](#configurationnotbackedup) — `GET /api/json/ncmdevice/configNotBackedUp`
- [Get Resources](#getresources) — `GET /api/json/ncmdevice/getResources`
- [Get Configuration Contents](#getconfigurationcontents) — `GET /api/json/ncmdevice/getConfigContents`
- [Get Configuration File Types](#getconfigurationfiletypes) — `GET /api/json/ncmdevice/getConfigFileTypes`
- [Get NCM Devices List](#getncmdeviceslist) — `GET /api/json/ncmdevice/getNCMDevicesList`
- [Baseline Running Conflict](#baselinerunningconflict) — `GET /api/json/ncmdevice/baseRunningConflict`
- [Baseline Running No Conflict](#baselinerunningnoconflict) — `GET /api/json/ncmdevice/baseRunningNoConflict`
- [Update Host Using SNMP](#updatehostusingsnmp) — `POST /api/json/ncmdevice/updateHostUsingSNMP`
- [Sync Hostname From OPM](#synchostnamefromopm) — `POST "http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM`
- [Update NCM Interface Details](#updatencminterfacedetails) — `POST /api/json/ncmdevice/updateNCMInterfaceDetails`
- [Discover VLAN Details](#discovervlandetails) — `POST /api/json/ncmdevice/discoverVlanDetails`
- [Get Device VLAN Details](#getdevicevlandetails) — `GET /api/json/ncmdevice/getDevVlanDetails`
- [Get Interface VLAN Last Change Details](#getinterfacevlanlastchangedetails) — `GET /api/json/ncmdevice/getIntfVlanLastChangeDetails`
- [Get Device Interfaces](#getdeviceinterfaces) — `GET /api/json/ncmdevice/getV2DevInterfaces`
- [Get NCM Non Inventory Devices From OPM](#getncmnoninventorydevicesfromopm) — `GET /api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm`
- [Handle RMM Shortfall](#handlermmshortfall) — `POST /api/json/ncmdevice/handleRMMShortfall`
- [Get Device Count](#getdevicecount) — `GET /api/json/ncmdevice/getDeviceCount`
- [Delete Device](#deletedevice) — `POST /api/json/ncmdevice/deleteDevice`
- [Get Aruba Power Supply Details](#getarubapowersupplydetails) — `GET /api/json/ncmdevice/getArubaPowerSupplyDetails`
- [Get Aruba Module Details](#getarubamoduledetails) — `GET /api/json/ncmdevice/getArubaModuleDetails`
- [Get Aruba Stack Info Details](#getarubastackinfodetails) — `GET /api/json/ncmdevice/getArubaCXStackInfo`
- [Get Aruba Stack Member Details](#getarubastackmemberdetails) — `GET /api/json/ncmdevice/getArubaCXStackMemberDetails`
- [Get Aruba Transceiver Details](#getarubatransceiverdetails) — `GET /api/json/ncmdevice/getArubaTransceiverDetails`
- [Get Aruba Inventory Details](#getarubainventorydetails) — `GET /api/json/ncmdevice/getArubaInventoryDetails`

<a id="getunmanageddevices"></a>
## Get Unmanaged Devices

- **Endpoint**: `getUnManagedDevices`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmdevice/getUnManagedDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getunmanageddevices

Provides the details of all unmanaged devices, including resource ID, Hostname name and IP Address.

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmdevice/getUnManagedDevices?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = UnmanagedDevices<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: ResourceName, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IP_ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "10",
    "page": 1,
    "rows": [
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 305
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 303
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 301
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 304
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 302
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 306
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 308
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 310
        },
        {
            "ProbeName": "",
            "ResourceName": "10.5.X.X",
            "IP_ADDRESS": "10.5.X.X",
            "id": 307
        },
        {
... (截斷，完整共 67 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listalldevices"></a>
## List All Devices

- **Endpoint**: `listAllDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/listAllDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listalldevices

@Deprecated: Provides a list of all managed devices in NCM. Its an older version API where response format quite different. Use "/api/json/v2/ncmdevice/listAllDevices" as alternative.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/listAllDevices?apiKey=********&SSHKEYID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SSHKEYID | ID of the SSH key | long | - | No |
| PROFILEID | Use this parameter to retrieve devices linked to a particular Credential Profile. The Profile ID can be found in the response of the credProfList API. | long | - | No |
| SEARCH_STRING | Use this parameter to search for devices by IPAddress, hostname, series, model, or DeviceType. | String | - | No |
| EXPORT_AS_INV_REPORT | Set to true if you want to export the details as Inventory Report. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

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
                true,
                "SSH",
                "Live",
                "10.5.X.X",
                "10.5.X.X",
                "Cisco Router",
                "[NA]",
                "[NA]",
                "IOS",
                "[NA]",
                "Backup__SUCCESS",
                false,
                "[NA]",
                "[NA]",
                "[NA]",
                "[NA]",
                true,
                "SUCCESS",
                false,
                true,
                "SUCCESS",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                true,
                "SSH",
                "Live",
                "10.5.X.X",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "[NA]",
                "FortiOS",
                "[NA]",
                "Backup__SUCCESS",
                false,
                "[NA]",
                "[NA]",
                "[NA]",
                "[NA]",
                true,
                "SUCCESS",
                false,
                true,
                "SUCCESS",
                ""
            ]
... (截斷，完整共 119 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listalldevicesv2"></a>
## List All Devices V2

- **Endpoint**: `listAllDevices`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmdevice/listAllDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listalldevicesv2

It is a primary API to get the details of devices that are managed in NCM.
Details that can be fetched are STARTUP_CONFLICT, SERIALNUMBER, DT_NAME, OPERATIONTYPE, ENDOFSUPPORTDATE, OPERATIONSTATUS, RESOURCENAME, OSTYPE, id (resourceId/deviceId), VALIDITY, DEVICE_TYPE, SERIES, ENDOFSALEDATE, BACKUP_STATUS, COMPLIANCE_STATUS, CUSTOM_COLUMN2, CUSTOM_COLUMN3, MANAGED, MODEL, CUSTOM_COLUMN1, PROTOCOL_DISPLAYNAME, BASELINE_CONFLICT, OSVERSION, REST_DT_ID, VENDOR, IP_ADDRESS

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmdevice/listAllDevices?apiKey=********&SSHKEYID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SSHKEYID | Use this parameter to retrieve devices associated with a specific SSH Key. The SSH Key ID can be obtained from the response of the listNCMSSHKeys API. | long | - | No |
| PROFILEID | Use this parameter to retrieve devices linked to a particular Credential Profile. The Profile ID can be found in the response of the credProfList API. | long | - | No |
| SEARCH_STRING | Use this parameter to search for devices by IPAddress, hostname, series, model, or DeviceType. | String | - | No |
| EXPORT_AS_INV_REPORT | Set to true if you want to export the details as Inventory Report. | boolean | - | No |
| skipMarkedDevices | This parameter is used only when NCM is used as Addon in RMM Central. In RMM Central when a device is deleted, we mark it as deleted, but it may not be deleted immediately. If this parameter is true, the returned devices will skip the devices that are marked for deletion. We use handleRMMShortfall API to mark the devices, instead of directly deleting them. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = Devices<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: VENDOR, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DT_NAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: DEVICE_TYPE, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: OSTYPE, Column Index: NCMResource__OSTYPE, Sortable: Yes, Search: Yes
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: SERIALNUMBER, Column Index: NCMResource__SERIALNUMBER, Sortable: Yes, Search: Yes
- Column Value: LAST_OPERATIONSTATUS, Column Index: NCMOperationStateHolder__OPERATIONSTATUS, Sortable: Yes, Search: No
- Column Value: STARTUP_CONFLICT, Column Index: NCMResourcesConfConflict__ISCONFLICT, Sortable: Yes, Search: No
- Column Value: COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: Yes, Search: No
- Column Value: BASELINE_CONFLICT, Column Index: NCMBaseRunningConflict__ISCONFLICT, Sortable: Yes, Search: No
- Column Value: CUSTOM_COLUMN1, Column Index: NCMResourceCustomColumn__COLUMNVALUE1, Sortable: Yes, Search: Yes
- Column Value: CUSTOM_COLUMN2, Column Index: NCMResourceCustomColumn__COLUMNVALUE2, Sortable: Yes, Search: Yes
- Column Value: CUSTOM_COLUMN3, Column Index: NCMResourceCustomColumn__COLUMNVALUE3, Sortable: Yes, Search: Yes
- Column Value: ENDOFSALEDATE, Column Index: NCMEoldata__EndOfSaleDate, Sortable: Yes, Search: No
- Column Value: ENDOFSUPPORTDATE, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "4",
    "page": 1,
    "rows": [
        {
            "DEVICE_TYPE": "Cisco Router",
            "SERIES": "[NA]",
            "STARTUP_CONFLICT": false,
            "BACKUP_STATUS": "SUCCESS",
            "DT_NAME": "Cisco IOS Router",
            "COMPLIANCE_STATUS": "[NA]",
            "OPERATIONTYPE": "Backup",
            "MANAGED": true,
            "MODEL": "[NA]",
            "PROTOCOL_DISPLAYNAME": "SSH",
            "OPERATIONSTATUS": "SUCCESS",
            "RESOURCENAME": "10.5.X.X",
            "VENDOR": "Cisco",
            "IP_ADDRESS": "10.5.X.X",
            "id": 1,
            "VALIDITY": true
        },
        {
            "DEVICE_TYPE": "FortiGate Firewall Version6",
            "SERIES": "[NA]",
            "STARTUP_CONFLICT": false,
            "BACKUP_STATUS": "SUCCESS",
            "DT_NAME": "FortiGate Firewall Version 6",
            "COMPLIANCE_STATUS": "[NA]",
            "OPERATIONTYPE": "Backup",
            "MANAGED": true,
            "MODEL": "[NA]",
            "PROTOCOL_DISPLAYNAME": "SSH",
            "OPERATIONSTATUS": "SUCCESS",
            "RESOURCENAME": "10.5.X.X",
            "REST_DT_ID": 1,
            "VENDOR": "Fortinet",
            "IP_ADDRESS": "10.5.X.X",
            "id": 2,
            "VALIDITY": true
        },
        {
            "DEVICE_TYPE": "ArubaOS-Cx Switch",
            "SERIES": "[NA]",
            "STARTUP_CONFLICT": "[NA]",
            "BACKUP_STATUS": "NOTSTARTED",
            "DT_NAME": "ArubaOS-CX Switch",
            "COMPLIANCE_STATUS": "[NA]",
            "OPERATIONTYPE": "None",
            "MANAGED": true,
            "MODEL": "[NA]",
            "PROTOCOL_DISPLAYNAME": "[NA]",
            "OPERATIONSTATUS": "NOTSTARTED",
            "RESOURCENAME": "10.5.X.X",
            "REST_DT_ID": 10,
            "VENDOR": "Aruba",
            "IP_ADDRESS": "10.5.X.X",
            "id": 309,
            "VALIDITY": false
... (截斷，完整共 96 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicesummary"></a>
## Device Summary

- **Endpoint**: `devSummary`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/devSummary`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicesummary

Provides a summary of device details including basic info, hardware specs, OS and model, configuration details with conflict status, compliance status, credential status, supported templates of the device's vendor, interface details, recent operation status, and export links for reports. Useful for monitoring, management, and audit of a specific device.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/devSummary?apiKey=********&snapType=NCMDevice&deviceid=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | No |
| ip | IPAddress of the device | - | ^(?:(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\|(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]).){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]).){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])))$ | No |
| snapType | Snapshot Name<br>@Internal: This parameter is intended for internal use to support loading the GUI with multiple tabs. The value should be set as NCMDevice, which provides metadata necessary for the internal GUI rendering framework. Its NOT A MANDATORY param. | - | ^(NCMDevice)$ | No |

**範例回應** (HTTP 200)

```json
{
    "devDetails": {
        "isTagAssociated": false,
        "showCustomColumn": true,
        "AssocSNMPProfile": "Public",
        "CredentialValidity": true,
        "ENDOFSUPPORTDATE": "31-Dec-2022",
        "restEnabled": false,
        "SystemDescriptionTruncated": "Cisco IOS Software, C2951...",
        "SystemContact": "test",
        "managed": true,
        "OSVersion": "15.4(3)M5",
        "AllConfigsSize": "547.64 KB",
        "HostName": "10.5.X.X",
        "cred": "SSH - TFTP",
        "SerialNo": "FGL153210AY",
        "credTitle": "Click here to update credentials.",
        "SUMMARY_NOT_AVAILABLE": false,
        "ENDOFSALEDATE": "09-Dec-2017",
        "SystemDescription": "Cisco IOS Software, C2951 Software (C2951-UNIVERSALK9-M), Version 15.4(3)M5, RELEASE SOFTWARE (fc1)rnTechnical Support: http://www.cisco.com/techsupportrnCopyright (c) 1986-2016 by Cisco Systems, Inc.rnCompiled Tue 09-Feb-16 05:48 by prod_rel_team",
        "DeviceTemplates": [
            {
                "templateDispName": "Cisco IOS Router",
                "templateName": "Cisco_IOS_Router"
            },
            {
                "templateDispName": "Cisco IOS Switch",
                "templateName": "Cisco_IOS_Switch"
            },
            {
                "templateDispName": "Cisco Aironet AccessPoint",
                "templateName": "Cisco_Aironet_AccessPoint"
            },
            {
                "templateDispName": "Cisco Access Server",
                "templateName": "Cisco_AccessServer"
            },
            {
                "templateDispName": "Cisco ASA",
                "templateName": "Cisco_ASA"
            },
            {
                "templateDispName": "Cisco ASA MultiContext",
                "templateName": "Cisco_ASA_MultiContext"
            },
            {
                "templateDispName": "Cisco CatOS Switch",
                "templateName": "Cisco_CatOS_Switch"
            },
            {
                "templateDispName": "Cisco CatOS Switch 1900",
                "templateName": "Cisco_CatOS_Switch_1900"
            },
            {
                "templateDispName": "Cisco Content Switch",
                "templateName": "Cisco_Content_Switch"
            },
            {
                "templateDispName": "Cisco PIX Firewall Version 7.x",
                "templateName": "Cisco_PIX_Firewall_Version_7"
... (截斷，完整共 597 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicesummaryforresourceid"></a>
## Get Device Summary For ResourceID

- **Endpoint**: `getDevSummaryforResId`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getDevSummaryforResId`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesummaryforresourceid

Provides the details of Backup Status, Compliance Status, EOL Status and Configuration Details of a specific device.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDevSummaryforResId?RESOURCEID=305&apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource id of the device | long | - | yes |
| HOSTNAME | Host Name of the device | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | yes |
| IPADDRESS | IPAddress of the device - When updating the IP address of an existing device, ensure that the new IP address does not already exist in NCM. Or else it If you need to switch IP addresses between two devices (A and B), use a temporary IP address (C) to swap them safely. | - | ^(?:(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\|(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]).){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]).){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])))$ | yes |
| OSVERSION | OS Version | - | ^([p{L}p{N}P{InBasicLatin}.,:s-_()[]])+$ | yes |
| OSTYPE | OS Type | - | ^([p{L}p{N}P{InBasicLatin}.,s-_[]])+$ | yes |
| MODEL | Model | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | yes |
| SERIES | Series | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | yes |
| SYSTEMDESCRIPTION | System Description | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | yes |
| SYSTEMLOCATION | System Location | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | yes |
| SYSTEMCONTACT | System Contact | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | yes |
| COLUMNNAME1 | Custom Column Name 1 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | yes |
| COLUMNNAME2 | Custom Column Name 2 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | yes |
| COLUMNNAME3 | Custom Column Name 3 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | yes |
| OLD_TEMPLATE_NAME | Old Device Template Name - This value can be obtained from the "templateName" field in the "DeviceTemplates" array within the response of the devSummary API for the corresponding device. | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | yes |
| NEW_TEMPLATE_NAME | New Device Template Name - This value can be obtained from the "templateName" field in the "DeviceTemplates" array within the response of the devSummary API for the corresponding device. | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | yes |

**範例回應** (HTTP 200)

```json
{
    "WarningCount": 1,
    "CritcalCount": 16,
    "ENDOFSALEDATE": "09-Dec-2017",
    "baseRunninConflict": {
        "conflict": false
    },
    "SuccessCount": 31,
    "StartupBaseline": {
        "image": "None",
        "versionId": 613,
        "versionNo": 2
    },
    "RunningBaseline": {
        "image": "None",
        "versionId": 621,
        "versionNo": 5
    },
    "startupRunninConflict": {
        "conflict": true
    },
    "ENDOFSUPPORTDATE": "31-Dec-2022",
    "MajorCount": 23,
    "Running": {
        "image": "Version 5",
        "versionId": 621,
        "versionNo": 5
    },
    "Startup": {
        "image": "Version 2",
        "versionId": 613,
        "versionNo": 2
    },
    "BackupStatus": "FAILURE"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatedevicesysteminformation"></a>
## Update Device System Information

- **Endpoint**: `updateDevSysInfo`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/updateDevSysInfo`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicesysteminformation

This API provides a way to manually update key attributes for multiple network devices, similar to the updateDevSummary API. With updateDevSysInfo, you can modify details such as Series, Model, OS Type, OS Version, System Description, System Location, System Contact, custom column values, End of Sale Date, and End of Support Date.
Key differences from updateDevSummary API:
- Enables bulk updates, allowing the same values to be applied to multiple devices at once.
- Devices are identified by their IP addresses instead of RESOURCEIDs.
- Only the required fields can be updated; not all parameters are mandatory.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/updateDevSysInfo?IPADDRESSES=["192.168.XX.XXX","192.168.XX.XXX"]&apiKey=********&SERIES="CiscoSeries"&ENDOFSALEDATE="09-Dec-2017"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IPADDRESSES | IPAddress | JSONArray | - | yes |
| OSVERSION | OS Version | - | ^([p{L}p{N}P{InBasicLatin}.,:s-_()[]])+$ | No |
| OSTYPE | OS Type | - | ^([p{L}p{N}P{InBasicLatin}.,s-_[]])+$ | No |
| MODEL | Model | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | No |
| SERIES | Series | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | No |
| SYSTEMDESCRIPTION | System Description | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | No |
| SYSTEMLOCATION | System Location | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | No |
| SYSTEMCONTACT | System Contact | - | ^([p{L}p{N}P{InBasicLatin}.,!:@#$%s-_\/'[]()])+$ | No |
| COLUMNNAME1 | Custom Column Name 1 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| COLUMNNAME2 | Custom Column Name 2 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| COLUMNNAME3 | Custom Column Name 3 | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| ENDOFSALEDATE | End of Sale Date - Date Format should be DD-Mmm-YYYY | - | ^(([0][1-9])\|([1-2][0-9])\|([3][0-1]))-(Jan\|Feb\|Mar\|Apr\|May\|Jun\|Jul\|Aug\|Sep\|Oct\|Nov\|Dec)-d{4}$ | No |
| ENDOFSUPPORTDATE | End of Support Date - Date Format should be DD-Mmm-YYYY | - | ^(([0][1-9])\|([1-2][0-9])\|([3][0-1]))-(Jan\|Feb\|Mar\|Apr\|May\|Jun\|Jul\|Aug\|Sep\|Oct\|Nov\|Dec)-d{4}$ | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Device system information is updated successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdeviceconfigletshistory"></a>
## Get Device Configlets History

- **Endpoint**: `getDevConfiglets`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getDevConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceconfigletshistory

This API returns the execution history of configuration scripts (Configlets) for a specific device. The response provides comprehensive information for each execution, including the status (Success or Failure), the description of the result, Audit ID, Configlet name, execution time, and Execution ID.
Note: You can use the EXECUTION_ID and RESOURCE_ID from this API response to download the Configlet execution PDF report via the NCMReportPDFGenerator API, or view detailed results using the detailedResult API.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDevConfiglets?apiKey=********&deviceId=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "gridData": [
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 669,
            "TemplateName": "Show Version Script",
            "ExceutionId": 6,
            "ExecutedAt": "Nov 04, 2025 11:47 AM",
            "rid": 305
        },
        {
            "Status": "FAILURE",
            "Description": "Failure occured during the operation execution",
            "AuditId": 664,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 5,
            "ExecutedAt": "Nov 04, 2025 11:45 AM",
            "rid": 305
        },
        {
            "Status": "FAILURE",
            "Description": "Failure occured during the operation execution",
            "AuditId": 646,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 4,
            "ExecutedAt": "Nov 03, 2025 19:42 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 644,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 3,
            "ExecutedAt": "Nov 03, 2025 19:40 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 642,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 2,
            "ExecutedAt": "Nov 03, 2025 19:39 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 640,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 1,
            "ExecutedAt": "Nov 03, 2025 19:38 PM",
            "rid": 305
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicesecurityreport"></a>
## Get Device Security Report

- **Endpoint**: `getDevReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/getDevReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesecurityreport

Get security report for Particular Device

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDevReport?apiKey=********&deviceId=101&reportType=SecurityAuditReport
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource ID of the device for which security report need to be generated | long | - | yes |
| reportType | Type of the security report - Device Configuration or Security Audit | - | ^(DeviceConfigurationReport\|SecurityAuditReport)$ | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Security audit report successfully generated for 10.5.X.X.","clientUrl":"http://test-123:8888/schedule_results/Nipper_Reports/SecurityAuditReport_For_23701_10.5.X.X.html","isNipperReport":false,"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="adddevicegroup"></a>
## Add Device Group

- **Endpoint**: `addDeviceGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/addDeviceGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#adddevicegroup

This API allows you to create a new Device Group or edit an existing Device Group by either selecting individual existing devices (using SpecificDeviceCriteria), including existing device groups as subgroups (SubGroup), or by specifying multiple selection criteria across various fields. Criteria options include Hostname, IP Address, Vendor, Device Type, Series, Model, OS Type, OS Version, System Location, System Description, System Contact, Backup Status, Startup-Running Conflict, Compliance Status, and Custom Column Values.
Note:
1. To retrieve information about existing devices, device groups, and available fields for criteria formation, use the getNCMDeviceSelectionDetails API.
2. To retrieve details of a specific device group that needs to be updated, use the deviceGroupEditPreRender API.
3. The parameter IS_EDIT_VIEW determines the intended operation for the Device Group, indicating whether the request is to add a new group or update an existing one.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/addDeviceGroup?apiKey=********&IS_EDIT_VIEW=false&DEVICE_GROUP_NAME="Chennai DG"&DG_DESCRIPTION="Chennai DG"&ComponentSelection="SpecificDeviceCriteria"&SELECTEDDEVICES=[101,102,103]&GLOBAL_DEVICE_GROUP=false&isDistribute=false&TAG_ID=2"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SELECTEDDEVICES | Resource ids of the devices - If ComponentSelection set to SpecifiDeviceCriteria, then this param will have an array of Resource Ids, and they can be obtained from getNCMDeviceSelectionDetails API. | JSONArray | - | No |
| SELECTEDDEVICEGROUPS | IDs of the device groups - If ComponentSelection set to SubGroup, then this param will have an array of Device Group Ids, and they can be obtained from getNCMDeviceSelectionDetails API. | JSONArray | - | No |
| DEVICE_GROUP_NAME | Name of the device group to be added/updated. | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | No |
| DG_DESCRIPTION | Description of the device group to be added/updated. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| GLOBAL_DEVICE_GROUP | This boolean value specifies the visibility or ownership of a device group—whether it is global (visible to all users) or private (visible only to the user who created it).<br>Note:<br>1. Only public groups will be available for compliance status.<br>2. Once a group is made public it can't be changed to private. | boolean | - | No |
| IS_EDIT_VIEW | This boolean value indicates the type of operation to be performed on the Device Group, specifying whether the action is to add a new group or edit an existing one. | boolean | - | No |
| ComponentSelection | Component Selection - The value may be set to SpecificDeviceCriteria, SubGroup, or DeviceByCriteria. This option determines the method for creating a device group: by selecting individual devices, including existing device groups, or specifying criteria-based selection. | - | ^(DeviceByCriteria\|SubGroup\|SpecificDeviceCriteria)$ | yes |
| QUERYID | Query ID - This value is required only when updating (editing) an existing device group. This value can be obtained from QUERYID filed from the response of deviceGroupEditPreRender API. | long | - | No |
| TAG_ID | For device group addition, this parameter associates the specified TAG to the Device Group only if the user does not already have any TAG assigned.<br>For device group editing, this parameter allows reassociation to the provided TAG from the existing TAG. However, associating a TAG to device groups that do not already have a TAG is not permitted.<br>Note: The TAG_ID can be retrieved from the response of the listAllTags API. | long | - | No |
| CRITERIA_LIST | When ComponentSelection is set to DeviceByCriteria, this parameter should contain a list of JSON objects representing the selection criteria.<br>Notes:<br>- Each JSON object must include four fields: Comparator, Field, Condition, and Value.<br>- The valid options for Field and Condition can be referenced from the parameters and condition fields in the response of the getNCMDeviceSelectionDetails API.<br>- Comparator value can be either "and" or "or".<br>Example:<br>[{"Comparator":"and","Field":"RESOURCENAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"VENDORNAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"DISPLAYTYPE","Condition":"LIKE","Value":"Cisco"}] | JSONArray | - | No |
| isDistribute | This parameter is relevant only for enterprise editions (Central) and specifies whether the device group created in Central should be added to all Probes. Note that distribution to probes is permitted only when adding a group; it is not allowed when editing an existing group. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Device group Core Devices added successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatedevicegroup"></a>
## Update Device Group

- **Endpoint**: `addDeviceGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/addDeviceGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicegroup

This API allows you to create a new Device Group or edit an existing Device Group by either selecting individual existing devices (using SpecificDeviceCriteria), including existing device groups as subgroups (SubGroup), or by specifying multiple selection criteria across various fields. Criteria options include Hostname, IP Address, Vendor, Device Type, Series, Model, OS Type, OS Version, System Location, System Description, System Contact, Backup Status, Startup-Running Conflict, Compliance Status, and Custom Column Values.
Note:
1. To retrieve information about existing devices, device groups, and available fields for criteria formation, use the getNCMDeviceSelectionDetails API.
2. To retrieve details of a specific device group that needs to be updated, use the deviceGroupEditPreRender API.
3. The parameter IS_EDIT_VIEW determines the intended operation for the Device Group, indicating whether the request is to add a new group or update an existing one.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/addDeviceGroup?apiKey=********&IS_EDIT_VIEW=true&DEVICE_GROUP_NAME="Chennai DG"&DG_DESCRIPTION="Chennai DG"&ComponentSelection="SpecificDeviceCriteria"&SELECTEDDEVICES=[101,102,103]&GLOBAL_DEVICE_GROUP=false&isDistribute=false&TAG_ID=2&DEVICE_GROUP_ID=307
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SELECTEDDEVICES | Resource ids of the devices - If ComponentSelection set to SpecifiDeviceCriteria, then this param will have an array of Resource Ids, and they can be obtained from getNCMDeviceSelectionDetails API. | JSONArray | - | No |
| SELECTEDDEVICEGROUPS | IDs of the device groups - If ComponentSelection set to SubGroup, then this param will have an array of Device Group Ids, and they can be obtained from getNCMDeviceSelectionDetails API. | JSONArray | - | No |
| DEVICE_GROUP_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| DEVICE_GROUP_NAME | Name of the device group to be added/updated. | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | No |
| DG_DESCRIPTION | Description of the device group to be added/updated. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| GLOBAL_DEVICE_GROUP | This boolean value specifies the visibility or ownership of a device group—whether it is global (visible to all users) or private (visible only to the user who created it).<br>Note:<br>1. Only public groups will be available for compliance status.<br>2. Once a group is made public it can't be changed to private. | boolean | - | No |
| IS_EDIT_VIEW | This boolean value indicates the type of operation to be performed on the Device Group, specifying whether the action is to add a new group or edit an existing one. | boolean | - | No |
| ComponentSelection | Component Selection - The value may be set to SpecificDeviceCriteria, SubGroup, or DeviceByCriteria. This option determines the method for creating a device group: by selecting individual devices, including existing device groups, or specifying criteria-based selection. | - | ^(DeviceByCriteria\|SubGroup\|SpecificDeviceCriteria)$ | yes |
| QUERYID | Query ID - This value is required only when updating (editing) an existing device group. This value can be obtained from QUERYID filed from the response of deviceGroupEditPreRender API. | long | - | No |
| TAG_ID | For device group addition, this parameter associates the specified TAG to the Device Group only if the user does not already have any TAG assigned.<br>For device group editing, this parameter allows reassociation to the provided TAG from the existing TAG. However, associating a TAG to device groups that do not already have a TAG is not permitted.<br>Note: The TAG_ID can be retrieved from the response of the listAllTags API. | long | - | No |
| CRITERIA_LIST | When ComponentSelection is set to DeviceByCriteria, this parameter should contain a list of JSON objects representing the selection criteria.<br>Notes:<br>- Each JSON object must include four fields: Comparator, Field, Condition, and Value.<br>- The valid options for Field and Condition can be referenced from the parameters and condition fields in the response of the getNCMDeviceSelectionDetails API.<br>- Comparator value can be either "and" or "or".<br>Example:<br>[{"Comparator":"and","Field":"RESOURCENAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"VENDORNAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"DISPLAYTYPE","Condition":"LIKE","Value":"Cisco"}] | JSONArray | - | No |
| isDistribute | This parameter is relevant only for enterprise editions (Central) and specifies whether the device group created in Central should be added to all Probes. Note that distribution to probes is permitted only when adding a group; it is not allowed when editing an existing group. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Device group Core Devices updated successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicegrouplist"></a>
## Get Device Group List

- **Endpoint**: `getDeviceGroupsList`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getDeviceGroupsList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicegrouplist

This API retrieves a concise list of all device groups available.
Use Cases:
- For quick reference, lookup, or mapping of device group IDs to their names.
- When only basic identification (ID and name) of device groups is required, rather than full details.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDeviceGroupsList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
"dGroups": [
{
"name": "All Devices Group",
"id": 1
},
{
"name": "Backup Failure Group",
"id": 4
},
{
"name": "Chennai Devices Group",
"id": 306
},
{
"name": "Chennai DG",
"id": 307
},
{
"name": "CIS Cisco ASA Group",
"id": 6
},
{
"name": "CIS Cisco IOS Group",
"id": 5
},
{
"name": "Cisco Only Group",
"id": 305
},
{
"name": "CiscoRouter Group",
"id": 2
},
{
"name": "Tenkasi DG",
"id": 308
}
]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listdevicegroupdetails"></a>
## List Device Group Details

- **Endpoint**: `listDeviceGroupDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/listDeviceGroupDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listdevicegroupdetails

This API retrieves supplementary information for a specified Device Group, including color codes for status visualization in the GUI. The response includes Device Group ID, Name, Description, backup status (Success, Failure, Not Backed Up), startup-running conflict status (InSync, Conflict, NotAvailable), compliance status (Compliant, Violation, NotAvailable), visibility as a public group, default group status, and the total number of devices in the group.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/listDeviceGroupDetails?apiKey=********&dGroupId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| dGroupId | ID of the device group - This value can be obtained from the response of getDeviceGroupsList API. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
 "dGroup": {
 "backupData": {
 "data": [
 [
 "Success",
 1,
 "backupStatus",
 "success"
 ],
 [
 "Failure",
 4,
 "backupStatus",
 "failure"
 ],
 [
 "Not Backed Up",
 10,
 "backupStatus",
 "not_backed_up"
 ]
 ]
 },
 "startupConflict": {
 "data": [
 [
 "In Sync",
 4,
 "startupStatus",
 "insync"
 ],
 [
 "Conflict",
 1,
 "startupStatus",
 "conflict"
 ],
 [
 "Not Available",
 10,
 "startupStatus",
 "NA"
 ]
 ]
 },
 "deviceCount": 15,
 "baselineConflict": {
 "data": [
 [
 "In Sync",
 0,
 "baselineStatus",
 "insync"
 ],
 [
 "Conflict",
 5,
 "baselineStatus",
 "conflict"
... (截斷，完整共 102 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatus"></a>
## BackUp Status

- **Endpoint**: `backupStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/backupStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#backupstatus

This API retrieves a list of devices from a specified device group based on their backup status, which can be Success, Failure, or Not Backed Up.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/backupStatus?apiKey=********&DEVICE_GROUP_ID=1&status=not_backed_up
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | yes |
| status | This param decides the Backup Status of the devices to be viewed. success : Lists devices whose backup status is marked as Success. failure : Lists devices with a backup status of Failure. not_backed_up : Lists devices that have not been backed up. | - | ^(success\|failure\|not_backed_up)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = backupStatus<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMResource__DISPLAYTYPE, Column Index: NCMResource__DISPLAYTYPE, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMOperationStateHolder__OPERATIONSTATUS, Column Index: NCMOperationStateHolder__OPERATIONSTATUS, Sortable: Yes, Search: No
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
"total": 1,
"records": "1",
"page": 1,
"rows": [
{
"id": 305,
"cell": [
305,
"SUCCESS",
"10.5.X.X",
"CiscoRouter",
"10.5.X.X",
"ComplianceCheck__SUCCESS",
true,
"Nov 04, 2025 16:20 PM",
""
]
}
]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="managedevice"></a>
## Manage Device

- **Endpoint**: `manage`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/manage`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#managedevice

This API is used to update the management status of selected network devices by marking them as "managed", enabling them to be actively managed through NCM operations.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/manage?apiKey=********&RESOURCEID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource ids of the devices | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Device(s) status changed to 'Manage' successfully ",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="unmanagedevice"></a>
## Unmanage Device

- **Endpoint**: `unmanage`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/unmanage`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#unmanagedevice

This API is used to update the management status of selected network devices by marking them "unmanaged", effectively excluding them from NCM operations. This option is useful when you want to retain configuration data and related information for the devices without actively managing them, as an alternative to deleting the devices immediately.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/unmanage?apiKey=********&RESOURCEID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource ids of the devices | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Device(s) status changed to 'Unmanage' successfully ",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="eoldatanotavailable"></a>
## EOL Data Not Available

- **Endpoint**: `eolDataNotAvailable`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/eolDataNotAvailable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eoldatanotavailable

This API retrieves a list of network devices whose End-of-Life (EOL) data is not available in the system.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/eolDataNotAvailable?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEEOLNAList,DEEOLNADeviceList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceNotEOL__EOLOPERATIONSTATUS, Column Index: NCMDeviceNotEOL__EOLOPERATIONSTATUS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "13",
    "page": 1,
    "rows": [
        {
            "id": 603,
            "cell": [
                603,
                "10.5.X.X",
                "10.5.X.X",
                "Paloalto device-state Backup",
                "[NA]",
                "[NA]",
                "DATANOTSENT",
                "",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "[NA]",
                "DATANOTSENT",
                "",
                ""
            ]
        },
        {
            "id": 3,
            "cell": [
                3,
                "10.5.X.X",
                "10.5.X.X",
                "HPE ArubaOS Switch",
                "[NA]",
                "[NA]",
                "DATANOTSENT",
                "",
                ""
            ]
        },
        {
            "id": 4,
            "cell": [
                4,
                "10.5.X.X",
                "10.5.X.X",
                "Juniper Router",
                "[NA]",
                "[NA]",
                "DATANOTSENT",
                "",
                ""
            ]
... (截斷，完整共 161 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="eoldevices"></a>
## EOL Devices

- **Endpoint**: `eolDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/eolDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eoldevices

List All EOL Devices

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/eolDevices?apiKey= ********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEEOLList,DEEOLDevicesList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMEoldata__EndOfSaleDate, Column Index: NCMEoldata__EndOfSaleDate, Sortable: Yes, Search: Yes
- Column Value: NCMEoldata__LastDateOfSupport, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="eolannounceddevices"></a>
## EOL Announced Devices

- **Endpoint**: `eolAnnouncedDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/eolAnnouncedDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eolannounceddevices

List All EOL Announced Devices

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/eolAnnouncedDevices?apiKey= ********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEEOLAnnouncedList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMEoldata__EndOfSaleDate, Column Index: NCMEoldata__EndOfSaleDate, Sortable: Yes, Search: Yes
- Column Value: NCMEoldata__LastDateOfSupport, Column Index: NCMEoldata__LastDateOfSupport, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatedns"></a>
## Update DNS

- **Endpoint**: `updateDNS`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/updateDNS`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedns

This API facilitates updating device hostnames by performing reverse DNS lookups to obtain the corresponding hostname for each provided IP address of the specified devices.
Note: In case of failure, IP Address will be updated as Hostname.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/updateDNS?apiKey=********&RESOURCEID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | The resource IDs of the devices whose Hostnames should be updated by performing reverse DNS lookup. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Host Name Updated Successfully Using DNS Server.",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicegroupaddprerender"></a>
## Device Group Add Prerender

- **Endpoint**: `deviceGroupAddPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/deviceGroupEditPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupaddprerender

This API supplies all the essential information needed to update an existing device group using the addDeviceGroup API for editing purposes. The response includes QUERYID, a required parameter for edit operations, which links the device group to its associated devices in the backend. Specifically, QUERYID references a SQL select query used to fetch the selected devices for the group.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/deviceGroupEditPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
  "LoginId": 1,
  "AllUnselectedHostMap": {
    "1": "10.5.X.X",
    "2": "10.5.X.X",
    "3": "10.5.X.X",
    "4": "10.5.X.X",
    "301": "10.5.X.X",
    "302": "10.5.X.X",
    "303": "10.5.X.X",
    "304": "10.5.X.X",
    "305": "10.5.X.X",
    "306": "10.5.X.X",
    "307": "10.5.X.X",
    "308": "10.5.X.X",
    "310": "10.5.X.X",
    "602": "10.5.X.X",
    "603": "10.5.X.X"
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicegroupeditprerender"></a>
## Device Group Edit Prerender

- **Endpoint**: `deviceGroupEditPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/deviceGroupEditPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupeditprerender

This API supplies all the essential information needed to update an existing device group using the addDeviceGroup API for editing purposes. The response includes QUERYID, a required parameter for edit operations, which links the device group to its associated devices in the backend. Specifically, QUERYID references a SQL select query used to fetch the selected devices for the group.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/deviceGroupEditPreRender?apiKey= ********&DEVICE_GROUP_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | The ID of the device group for which details are required to perform an update action using addDeviceGroup API. This value can be obtained from the response of getDeviceGroupsList API. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "CREATED_BY": "admin",
  "tagDisplayName": "Chennai",
  "GLOBAL_DEVICE_GROUP": true,
  "LoginId": 1,
  "DG_TYPE": "Static_Group",
  "QUERYID": 611,
  "DG_DESCRIPTION": "Chennai Devices Group",
  "AllUnselectedHostMap": {
    "1": "10.5.X.X",
    "2": "10.5.X.X",
    "3": "10.5.X.X",
    "4": "10.5.X.X",
    "301": "10.5.X.X",
    "302": "10.5.X.X",
    "303": "10.5.X.X",
    "304": "10.5.X.X",
    "305": "10.5.X.X",
    "306": "10.5.X.X",
    "307": "10.5.X.X",
    "308": "10.5.X.X",
    "310": "10.5.X.X",
    "602": "10.5.X.X",
    "603": "10.5.X.X"
  },
  "DEVICE_GROUP_ID": "306",
  "DEVICE_GROUP_NAME": "Chennai Devices Group"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="isprivatedevicegroup"></a>
## Is Private Device Group

- **Endpoint**: `isPrivateDeviceGroup`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/isPrivateDeviceGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isprivatedevicegroup

This API is used to check if the specified device group is a Private Group or not.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/isPrivateDeviceGroup?apiKey=********&DEVICE_GROUP_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | String | - | No |

**範例回應** (HTTP 200)

```json
{"isPrivateDeviceGroup":false,"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getresourcesforgroups"></a>
## Get Resources For Groups

- **Endpoint**: `getResourcesForGroups`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getResourcesForGroups`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresourcesforgroups

This API is useful for retrieving the RESOURCEIDs of all devices associated with the specified device groups. If a device belongs to multiple groups, its RESOURCEID will appear only once in the response, ensuring there are no duplicates.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getResourcesForGroups?apiKey=********&DEVICE_GROUP_ID=[201,202,203]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | List of device group IDs. This value can be obtained from the response of getDeviceGroupsList API. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "Resources": [
        603,
        1,
        2,
        3,
        4,
        307,
        310,
        308,
        306,
        302,
        304,
        301,
        303,
        602,
        305
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getciscoinventory"></a>
## Get Cisco Inventory

- **Endpoint**: `getCiscoInventory`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getCiscoInventory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getciscoinventory

This API retrieves details from Cisco inventory data, including fields such as Name, Description, PID, VID, and Serial Number.
Note:
This API is specific to devices added under the Cisco vendor. For devices from other vendors, the response will be an empty list.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getCiscoInventory?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "C2921/C2951 AC Power Supply",
                "C2921/C2951 AC Power Supply",
                "PWR-2921-51-AC",
                "V02",
                "QCS1528H2BT"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "CISCO2951/K9",
                "CISCO2951/K9 chassis, Hw Serial#: FGL153210AY, Hw Revision: 1.1",
                "CISCO2951/K9",
                "V03",
                "FGL153210AY"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="uploadconfigurationdevicesprerender"></a>
## Upload Configuration Devices Prerender

- **Endpoint**: `uploadConfigDevicesPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/uploadConfigDevicesPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevicesprerender

This API retrieves preliminary details for the specified devices, such as hostnames and common labels that can be used later when uploading configurations via the uploadConfigDevices API. If only a single device is specified, it also provides any unsupported download operations for that device. By using LabelIDs obtained from the response along with the ResourceIDs, you can fetch details of associated configurations through the labelConfigDetails API.
In summary, this API returns the list of common labels available across the specified devices. If no common label exists, an empty list is returned.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/uploadConfigDevicesPrerender?apiKey=********&RESOURCEIDS=[305,306,307]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEIDS | Resource ids of the devices | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "RESOURCENAME_LIST": [
    "10.5.X.X",
    "10.5.X.X"
  ],
  "DOWNLOADLABELDATA": [
    {
      "LABEL_ID": 1,
      "LABEL_NAME": "BASELINE"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="uploadconfigurationdevices"></a>
## Upload Configuration Devices

- **Endpoint**: `uploadConfigDevices`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/uploadConfigDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevices

This API enables bulk configuration uploads to devices based on their label names, making it easier to efficiently manage and update multiple devices at once.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/uploadConfigDevices?apiKey=********&RESOURCE_ID=[305]&LABEL_NAME="BASELINE"&DOWNLOAD_OPTION="DOWNLOAD_LATER"&SCHEDULE_DATE="10/10/2026"&SCHEDULE_HOUR=10&SCHEDULE_MINUTE=10
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| LABEL_NAME | Name of the label - This value can be obtained from the field DOWNLOADLABELDATA in the response of updateConfigDevicesPrerender API. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| RESOURCE_ID | Resource ids of the devices | JSONArray | - | No |
| DEVICE_GROUP_ID | ID of the device group | long | - | No |
| DOWNLOAD_OPTION | Download Option - The value can be either DOWNLOAD_LATER or DOWNLOAD_NOW, indicates that you want to upload Now or Schedule later with the help of SCHEDULE_DATE, SCHEDULE_HOUR and SCHEDULE_MINUTE params.<br>@Deprecated: DOWNLOAD_LATER option is deprecated. | - | ^(DOWNLOAD_LATER\|DOWNLOAD_NOW)$ | No |
| SCHEDULE_DATE | Schedule Date - The format of the date must be DD/MM/YYYY. | - | ^((0[1-9]\|[1-2][0-9]\|3[0-1])/(0[1-9]\|1[0-2])/[0-9]{4})$ | No |
| SCHEDULE_HOUR | Schedule Hours in HH (24 Hours Format) | - | ^([01]?d\|2[0-3])$ | No |
| SCHEDULE_MINUTE | Schedule Minutes in MM | - | ^([0-5]?d)$ | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Label-based upload Triggered successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="uploadconfigurationprerenderbydraftid"></a>
## Upload Configuration Prerender By DraftID

- **Endpoint**: `uploadConfigPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/uploadConfigPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbydraftid

This API provides preliminary information for a specified DRAFT_ID. The response includes whether upload approval is required, the configuration file ID (to be supplied to the exeUploadConfig API), any unsupported operations, the configuration file type like Running/Startup, the type of upload like Draft based and the current status indicating whether the upload is allowed.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/uploadConfigPreRenders?apiKey=********&DRAFT_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DRAFT_ID | Draft Id - This value can be obtained from getDevDrafts API. | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "DOWNLOAD_NEEDS_APPROVAL": false,
  "DOWNLOAD_TYPE": "DRAFT_BASED",
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "DOWNLOAD_AS": "Running",
  "CONFIG_ID": "302",
  "IS_DOWNLOAD_ALLOWED": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="uploadconfigurationprerenderbyversionid"></a>
## Upload Configuration Prerender By VersionID

- **Endpoint**: `uploadConfigPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/uploadConfigPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbyversionid

This API provides preliminary information for a specified VERSION_ID. The response includes whether upload approval is required, the configuration file ID (to be supplied to the exeUploadConfig API), any unsupported operations, the configuration file type like Running/Startup, the type of upload like Version based and the current status indicating whether the upload is allowed.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/uploadConfigPreRenders?apiKey= ********&VERSION_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VERSION_ID | Version Id - This value can be obtained from getDevChanges API. | long | - | No |
| DOWNLOAD_TYPE | Download Type - VERSION_BASED or DRAFT_BASED | - | ^(VERSION_BASED\|DRAFT_BASED)$ | No |
| DOWNLOAD_AS | Download As - Type of the configuration Startup or Running | - | ^(Startup\|Running)$ | No |
| COMMENT | Comment - A text filed that can be used to describe about the config upload operation. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| DOWNLOAD_OPTION | Download Option - The value can be either DOWNLOAD_LATER or DOWNLOAD_NOW, indicates that you want to upload Now or Schedule later with the help of SCHEDULE_DATE, SCHEDULE_HOUR and SCHEDULE_MINUTE params.<br>Note: It is not mandatory to specify if the request is for DOWNLOAD_NOW. | - | ^(DOWNLOAD_LATER\|DOWNLOAD_NOW)$ | No |
| SCHEDULE_DATE | Schedule Date - The format of the date must be DD/MM/YYYY. | - | ^((0[1-9]\|1[0-2])/(0[1-9]\|[1-2][0-9]\|3[0-1])/[0-9]{4})$ | No |
| SCHEDULE_HOUR | Schedule Hours in HH (24 Hours Format) | - | ^([01]?d\|2[0-3])$ | No |
| SCHEDULE_MINUTE | Schedule Minutes in MM | - | ^([0-5]?d)$ | No |
| SCHEDULE_TYPE | Schedule Type - The value can be either "Now" or "Only Once", which is similar to Download Option. It is required to specify "Now" for DOWNLOAD_NOW and "Only Once" for DOWNLOAD_LATER". | - | ^(Once Only\|Now)$ | No |

**範例回應** (HTTP 200)

```json
{
  "DOWNLOAD_NEEDS_APPROVAL": false,
  "DOWNLOAD_TYPE": "VERSION_BASED",
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "DOWNLOAD_AS": "Running",
  "CONFIG_ID": "621",
  "IS_DOWNLOAD_ALLOWED": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicetemplates"></a>
## Device Templates

- **Endpoint**: `deviceTemplates`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmdevice/deviceTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicetemplates

This API retrieves the basic information for all device templates, including template ID, display name, description, category, OS type, vendor name, the ID of associated REST template (if any) and the number of devices linked to each template. Additionally, if the CUSTOM parameter is set to true, the API will return details exclusively for custom device templates.

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmdevice/deviceTemplates?apiKey=********&restTemplateId=6
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOM | If the value of the set to true, then it will return details exclusively for custom device templates. Else it will return details of all device templates. | boolean | - | No |
| restTemplateId | ID of the REST template - The value can be obtained from the response of getAllRESTTemplates API. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEDeviceTemplates,DECustomDeviceTemplates,DEFilteredDeviceTemplates<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMVendor__DISPLAYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMVendor__DISPLAYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMVendor__DISPLAYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: VENDORNAME, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: OSTYPE, Column Index: NCMDeviceTemplate__OSTYPE, Sortable: Yes, Search: Yes
- Column Value: CATEGORY, Column Index: NCMDeviceCategory__CATEGORY, Sortable: Yes, Search: Yes
- Column Value: RESOURCE_COUNT, Column Index: RESOURCE_COUNT, Sortable: Yes, Search: No
- Column Value: DESCRIPTION, Column Index: NCMDeviceTemplate__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceTemplate__DISPLAYNAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMVendor__VENDORNAME, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceTemplate__OSTYPE, Column Index: NCMDeviceTemplate__OSTYPE, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceTemplate__DESCRIPTION, Column Index: NCMDeviceTemplate__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="multiconfigurationtemplates"></a>
## Multi Configuration Templates

- **Endpoint**: `multiConfigTemplates`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmdevice/multiConfigTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#multiconfigurationtemplates

This API retrieves basic information for MultiConfig device templates, including the template ID, display name, category, vendor name, and the number of devices associated with each template.

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmdevice/multiConfigTemplates?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = multiConfigTemplates<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMDeviceTemplate__DISPLAYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMDeviceTemplate__DISPLAYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMDeviceTemplate__DISPLAYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DISPLAYNAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: VENDOR, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: CATEGORY, Column Index: NCMDeviceCategory__CATEGORY, Sortable: Yes, Search: Yes
- Column Value: RESOURCE_COUNT, Column Index: RESOURCE_COUNT, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "5",
    "page": 1,
    "rows": [
        {
            "DISPLAYNAME": "FortiGate Firewall Version 6",
            "CATEGORY": "Firewall",
            "VENDOR": "Fortinet",
            "id": 257,
            "RESOURCE_COUNT": 1
        },
        {
            "DISPLAYNAME": "Cisco ASA MultiContext",
            "CATEGORY": "Firewall",
            "VENDOR": "Cisco",
            "id": 25,
            "RESOURCE_COUNT": 0
        },
        {
            "DISPLAYNAME": "PaloAlto Firewall PA-4000",
            "CATEGORY": "Firewall",
            "VENDOR": "PaloAlto",
            "id": 170,
            "RESOURCE_COUNT": 0
        },
        {
            "DISPLAYNAME": "Cisco Nexus VDC",
            "CATEGORY": "General",
            "VENDOR": "Cisco",
            "id": 252,
            "RESOURCE_COUNT": 0
        },
        {
            "DISPLAYNAME": "Infoblox NIOS",
            "CATEGORY": "General",
            "VENDOR": "Infoblox",
            "id": 346,
            "RESOURCE_COUNT": 0
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="shareddevicetemplates"></a>
## Shared Device Templates

- **Endpoint**: `sharedDeviceTemplates`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/sharedDeviceTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#shareddevicetemplates

This API retrieves basic information for shared device templates. For each shared template, it returns details such as the tested build version, device template name, description, operating system type, vendor name, template XML file, the user or team who shared it, a unique record ID, and the date and time the template was added. The record ID will be used to import/export a particular shared template using importSharedTemplate and exportSharedTemplate APIs.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/sharedDeviceTemplates?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "gridData": [
        {
            "Tested_Version": "126277",
            "Description1": "For Siemens Scalance Switches",
            "OS_Type": "",
            "Vendor_Name": "Siemens",
            "Device_Template_XML": "Siemens_Scalance_Switch.xml",
            "Shared_By": "NCM",
            "Device_Template_Name": "Siemens Scalance Switch",
            "RECORDID": "189709000041000001",
            "Added_Time": "20-Feb-2023 18:18:18"
        },
        {
            "Tested_Version": "126150",
            "Description1": "Raisecom",
            "OS_Type": "RaiseComOS",
            "Vendor_Name": "Raisecom",
            "Device_Template_XML": "Raisecom_Switch.xml",
            "Shared_By": "NCM",
            "Device_Template_Name": "Raisecom Switch",
            "RECORDID": "189709000041000002",
            "Added_Time": "30-Jan-2023 12:22:12"
        },
        {
            "Tested_Version": "126258",
            "Description1": "For ZyXEL devices",
            "OS_Type": "ZyNOS",
            "Vendor_Name": "ZyXEL",
            "Device_Template_XML": "ZyXEL_Device.xml",
            "Shared_By": "NCM",
            "Device_Template_Name": "ZyXEL Device",
            "RECORDID": "189709000041000003",
            "Added_Time": "16-Dec-2022 15:40:26"
        },
        {
            "Tested_Version": "126258",
            "Description1": "For Transition Network Switch devices",
            "OS_Type": "",
            "Vendor_Name": "TransitionNetworks",
            "Device_Template_XML": "Transition_Networks_Switch.xml",
            "Shared_By": "NCM",
            "Device_Template_Name": "Transition Networks Switch",
            "RECORDID": "189709000041000004",
            "Added_Time": "16-Dec-2022 15:39:14"
        },
        {
            "Tested_Version": "126150",
            "Description1": "",
            "OS_Type": "",
            "Vendor_Name": "Cisco",
            "Device_Template_XML": "Cisco_Firepower_Threat_Defense.xml",
            "Shared_By": "NCM",
            "Device_Template_Name": "Cisco Firepower Threat Defense",
            "RECORDID": "189709000041000005",
            "Added_Time": "12-Dec-2022 11:53:51"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="isipaddressavailable"></a>
## Is IPAddress Available

- **Endpoint**: `isIPAvailable`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/isIPAvailable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isipaddressavailable

This API checks if a device exists with the specified IP address.
If a matching device is found, the API returns the resourceId of the device and a success status message.
If no matching device is found, the API returns -1 for resourceId with an appropriate failure status message.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/isIPAvailable?apiKey=********&IPADDRESS="192.168.XX.XX"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IPADDRESS | The IP address of the device to be verified. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |

**範例回應** (HTTP 200)

```json
{
    "resourceId": 301,
    "statusMsg": "Success",
    "ErrorType": "NoError",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationconflicts"></a>
## Configuration Conflicts

- **Endpoint**: `configConflicts`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/configConflicts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationconflicts

Retrieves details of devices within a specified device group (DG_ID) where the startup and running configurations are in conflict.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/configConflicts?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group/ This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEConflictList,DEConflictsList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes
- Column Value: NCMClientOperationStatus__DISPLAYNAME, Column Index: NCMClientOperationStatus__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: ShowConfilct, Column Index: ShowConfilct, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "id": 305,
            "cell": [
                305,
                true,
                "SSH - TFTP",
                "10.5.X.X",
                "Cisco Router",
                "CISCO2951/K9",
                "Nov 07, 2025 13:15 PM",
                "Upload Failed",
                "images/icon_csh_failed.gif",
                "FAILURE",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationnoconflicts"></a>
## Configuration No Conflicts

- **Endpoint**: `configNoConflicts`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/configNoConflicts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationnoconflicts

Retrieves details of devices within a specified device group (DG_ID) where the startup and running configurations are in sync.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/configNoConflicts?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DENoConflictList,DEConflictsNAList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes
- Column Value: NCMClientOperationStatus__DISPLAYNAME, Column Index: NCMClientOperationStatus__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "4",
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                true,
                "SSH",
                "10.5.X.X",
                "Cisco Router",
                "[NA]",
                "Nov 07, 2025 09:00 AM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                true,
                "TELNET",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "Nov 07, 2025 12:26 PM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 3,
            "cell": [
                3,
                true,
                "SSH",
                "10.5.X.X",
                "HPE ArubaOS Switch",
                "[NA]",
                "Nov 07, 2025 09:00 AM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
... (截斷，完整共 82 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationnotbackedup"></a>
## Configuration Not Backed Up

- **Endpoint**: `configNotBackedUp`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/configNotBackedUp`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationnotbackedup

Retrieves details of devices within a specified device group (DG_ID) that have not been backed up.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/configNotBackedUp?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEConflictNAList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes
- Column Value: NCMClientOperationStatus__DISPLAYNAME, Column Index: NCMClientOperationStatus__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "12",
    "rows": [
        {
            "id": 301,
            "cell": [
                301,
                true,
                "SSH",
                "10.5.X.X",
                "Cisco Router",
                "CiscoModel",
                "Nov 10, 2025 10:56 AM",
                "Script Execution",
                "images/icon_csh_failed.gif",
                "FAILURE",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 602,
            "cell": [
                602,
                false,
                "[NA]",
                "10.5.X.X",
                "PanOS",
                "[NA]",
                null,
                "Script Execution",
                "images/icon_csh_failed.gif",
                "FAILURE",
                "NOTREADY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                false,
                "[NA]",
                "10.5.X.X",
                "FortiOS Device",
                "[NA]",
                null,
                "Script Execution",
                "images/icon_csh_failed.gif",
                "FAILURE",
                "NOTREADY",
                "10.5.X.X",
                "",
                ""
            ]
... (截斷，完整共 234 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getresources"></a>
## Get Resources

- **Endpoint**: `getResources`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getResources`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresources

This API retrieves a list of hostnames and resource IDs for all devices associated with the user.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getResources?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "RESOURCES": [
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 603
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 1
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 2
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 3
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 309
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 4
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 307
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 310
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 308
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 306
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 604
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 605
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 302
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 304
        },
        {
            "RESOURCENAME": "10.5.X.X",
... (截斷，完整共 76 行，見 ncm-api-full.json)
```

> Rate limit: 10 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigurationcontents"></a>
## Get Configuration Contents

- **Endpoint**: `getConfigContents`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getConfigContents`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationcontents

This API is designed to fetch essential information about configurations that have been backed up on a device. For each configuration, the API provides details such as the configuration version ID, annotation (description of the backup event), timestamp of when the backup occurred, whether the version is a baseline, version number, and the user who made the change.
The API filters results based on the specified configuration file type - such as Draft, Startup, Running, VLAN, or Interface using the FileType parameter. This helps users focus on a particular category of configurations and provides relevant inputs for comparing two configurations and obtaining differences using the getConflictDiffdetails API.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getConfigContents?apiKey=********&RESOURCEID=305&FileType="Running"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource id of the device | long | - | yes |
| FileType | File Type - The value can be Draft, Startup, Running, VLAN, Interface, or other supported types. | - | [p{L}p{N}s]+ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "CONFIGS": [
        {
            "VERSION_ID": 4,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 13:04 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 4",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 3,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 13:03 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 3",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 2,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 12:58 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 2",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 1,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 12:43 PM",
            "IS_BASELINE": true,
            "VERSION_NO": "Version 1",
            "CHANGED_BY": "Not Available"
        }
    ]
}
```

> Rate limit: 20 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigurationfiletypes"></a>
## Get Configuration File Types

- **Endpoint**: `getConfigFileTypes`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getConfigFileTypes`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationfiletypes

This API is used to retrieve the list of available configuration file types for a specified device. The resulting file types can be utilized as filters when calling the getConfigContents API to view specific configuration categories.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getConfigFileTypes?apiKey=********&RESOURCEID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource id of the device | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"CONFIGFILETYPE":["Startup","Running","Vlan"]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getncmdeviceslist"></a>
## Get NCM Devices List

- **Endpoint**: `getNCMDevicesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getNCMDevicesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmdeviceslist

This API retrieves the list of devices and device groups that are available for the default-admin. Access to this API is restricted to the "admin" user only. The returned response includes device group information, device IDs and IP addresses, available tags, and configuration groups.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getNCMDevicesList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "remainingGroup": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "309": "Inactive Devices"
    },
    "ncmseltagIds": {},
    "selectedGroup": {},
    "remainingDevices": {
        "1": "10.5.X.X",
        "2": "10.5.X.X",
        "310": "10.5.X.X",
        "3": "10.5.X.X",
        "4": "10.5.X.X",
        "301": "10.5.X.X",
        "302": "10.5.X.X",
        "303": "10.5.X.X",
        "304": "10.5.X.X",
        "602": "10.5.X.X",
        "305": "10.5.X.X",
        "603": "10.5.X.X",
        "306": "10.5.X.X",
        "307": "10.5.X.X",
        "604": "10.5.X.X",
        "308": "10.5.X.X",
        "605": "10.5.X.X",
        "309": "10.5.X.X"
    },
    "ncmremtagIds": {
        "1": "Chennai",
        "2": "Tenkasi"
    },
    "isSpecificDevice": false,
    "isTagsSelected": false,
    "selectedDevices": {},
    "selectedConfigletGrp": {},
    "remainingConfigletGrp": {}
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="baselinerunningconflict"></a>
## Baseline Running Conflict

- **Endpoint**: `baseRunningConflict`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/baseRunningConflict`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#baselinerunningconflict

Retrieves details of devices within a specified device group (DG_ID) where the baseline and running configurations are in conflict.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/baseRunningConflict?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEBaseRunningConflictList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes
- Column Value: NCMClientOperationStatus__DISPLAYNAME, Column Index: NCMClientOperationStatus__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "4",
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                true,
                "SSH",
                "10.5.X.X",
                "Cisco Router",
                "[NA]",
                "Nov 07, 2025 09:00 AM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                true,
                "TELNET",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "Nov 07, 2025 12:26 PM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        },
        {
            "id": 3,
            "cell": [
                3,
                true,
                "SSH",
                "10.5.X.X",
                "HPE ArubaOS Switch",
                "[NA]",
                "Nov 07, 2025 09:00 AM",
                "Compliance Check",
                "images/icon_csh_success.gif",
                "SUCCESS",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
... (截斷，完整共 82 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="baselinerunningnoconflict"></a>
## Baseline Running No Conflict

- **Endpoint**: `baseRunningNoConflict`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/baseRunningNoConflict`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#baselinerunningnoconflict

Retrieves details of devices within a specified device group (DG_ID) where the baseline and running configurations are in sync.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/baseRunningNoConflict?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEBaseRunningConflictNAList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: Yes
- Column Value: NCMClientOperationStatus__DISPLAYNAME, Column Index: NCMClientOperationStatus__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "id": 305,
            "cell": [
                305,
                true,
                "SSH - TFTP",
                "10.5.X.X",
                "Cisco Router",
                "CISCO2951/K9",
                "Nov 07, 2025 13:15 PM",
                "Upload Failed",
                "images/icon_csh_failed.gif",
                "FAILURE",
                "READY",
                "10.5.X.X",
                "",
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatehostusingsnmp"></a>
## Update Host Using SNMP

- **Endpoint**: `updateHostUsingSNMP`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/updateHostUsingSNMP`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatehostusingsnmp

This API enables bulk updating of device hostnames using SNMP. By default, it attempts to update the hostname for each selected device using its associated SNMP credential profile. If the update fails or no profile is associated with a device, the API will sequentially retry the update using other specified SNMP profiles. As the API processes multiple profiles and includes retry attempts, there may be a delay in completing hostname updates across all selected devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/updateHostUsingSNMP?apiKey=********&ComponentSelection=SpecificDevice&SELECTEDDEVICES=[301,305,309]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICEGROUPSELECTION | ID of the device group. | long | - | No |
| SELECTEDDEVICES | Resource ids of the devices - This param is required when ComponentSelection is set to SpecificDevice | JSONArray | - | No |
| SELECTEDPROFILES | Selected Profiles - This param is not a mandatory param, but you can pass a list of profile names to be used for retrying the update of hostnames in case of failures. | JSONArray | - | No |
| ComponentSelection | Component Selection - This value can be either DeviceGroup or SpecificDevice. | - | ^(DeviceGroup\|SpecificDevice)$ | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Hostname updation initiated successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="synchostnamefromopm"></a>
## Sync Hostname From OPM

- **Endpoint**: `syncHostnameFromOPM`
- **Method**: `POST`
- **Path**: `"http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#synchostnamefromopm

This API is available exclusively for OPM and OPMPlus editions where NCM acts as an add-on product. It enables bulk updating of NCM device hostnames using the hostnames from OPM.

**範例 URL**

```
"http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM?apiKey=********&ComponentSelection="SpecificDevice"&SELECTEDDEVICES=[301,305,309]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ComponentSelection | Component Selection - This value can be either DeviceGroup or SpecificDevice. | - | ^(DeviceGroup\|SpecificDevice)$ | yes |
| DEVICEGROUPSELECTION | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. | long | - | No |
| SELECTEDDEVICES | Resource ids of the devices - This param is required when ComponentSelection is set to SpecificDevice | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Host Name sync from OpM initiated successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatencminterfacedetails"></a>
## Update NCM Interface Details

- **Endpoint**: `updateNCMInterfaceDetails`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/updateNCMInterfaceDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatencminterfacedetails

This API initiates an interface update action for the specified device. The interfaces are populated via REST, SNMP, or CLI protocols based on credentials that were associated to the device.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/updateNCMInterfaceDetails?apiKey=********&resourceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Interface discovery initiated successfully. Please refresh the widget after sometime",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="discovervlandetails"></a>
## Discover VLAN Details

- **Endpoint**: `discoverVlanDetails`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/discoverVlanDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#discovervlandetails

This API initiates an VLAN update action for the specified device using SNMP protocol. Make sure that if right SNMP credentials were provided for the device.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/discoverVlanDetails?apiKey=********&resourceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "VLAN discovery initiated successfully. Please refresh the widget after sometime",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicevlandetails"></a>
## Get Device VLAN Details

- **Endpoint**: `getDevVlanDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getDevVlanDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicevlandetails

This API retrieves VLAN information for the specified device, including details such as VLAN ID, name, index, and status.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDevVlanDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "5",
    "page": 1,
    "rows": [
        {
            "id": 41,
            "cell": [
                41,
                "default",
                1,
                "unknown"
            ]
        },
        {
            "id": 42,
            "cell": [
                42,
                "fddi-default",
                1002,
                "unknown"
            ]
        },
        {
            "id": 43,
            "cell": [
                43,
                "token-ring-default",
                1003,
                "unknown"
            ]
        },
        {
            "id": 44,
            "cell": [
                44,
                "fddinet-default",
                1004,
                "unknown"
            ]
        },
        {
            "id": 45,
            "cell": [
                45,
                "trnet-default",
                1005,
                "unknown"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getinterfacevlanlastchangedetails"></a>
## Get Interface VLAN Last Change Details

- **Endpoint**: `getIntfVlanLastChangeDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getIntfVlanLastChangeDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getinterfacevlanlastchangedetails

This API retrieves the last updated timestamps for both the Interfaces and VLAN data of the specified device.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getIntfVlanLastChangeDetails?apiKey=********&resourceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "vlanLastUpdate": "Nov 11, 2025 04:06 PM",
    "intfLastUpdate": "Nov 11, 2025 03:13 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdeviceinterfaces"></a>
## Get Device Interfaces

- **Endpoint**: `getV2DevInterfaces`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getV2DevInterfaces`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceinterfaces

This API is used the fetch the details of interfaces of a specified device, including Interface Name, IP Address, Type, Admin Status, Operation Status, In Speed, Out Speed, NetMask and MACAddress.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getV2DevInterfaces?apiKey=********&deviceId=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "15",
    "page": 1,
    "rows": [
        {
            "id": 31,
            "cell": [
                31,
                "Backplane-GigabitEthernet0/3",
                "[NA]",
                "ethernet-csmacd",
                "Up",
                "Up",
                "1 Gbps",
                "NA",
                "NA",
                "44 d3 ca 39 42 c3"
            ]
        },
        {
            "id": 35,
            "cell": [
                35,
                "Embedded-Service-Engine0/0",
                "[NA]",
                "ethernet-csmacd",
                "Down",
                "Down",
                "10 Mbps",
                "NA",
                "NA",
                "00 00 00 00 00 00"
            ]
        },
        {
            "id": 32,
            "cell": [
                32,
                "GigabitEthernet0/0",
                "10.5.X.X",
                "ethernet-csmacd",
                "Up",
                "Down",
                "1 Gbps",
                "NA",
                "10.5.X.X",
                "44 d3 ca 39 42 c0"
            ]
        },
        {
            "id": 33,
            "cell": [
                33,
                "GigabitEthernet0/1",
                "10.5.X.X",
                "ethernet-csmacd",
                "Up",
                "Down",
                "999.999 Mbps",
... (截斷，完整共 232 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getncmnoninventorydevicesfromopm"></a>
## Get NCM Non Inventory Devices From OPM

- **Endpoint**: `getNcmNonInventoryDevicesFromOpm`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmnoninventorydevicesfromopm

This API retrieves details of devices that have been added to OPM but are not yet present in NCM. The response includes devices from the following categories: Switch, Router, Wireless, Firewall, Unknown, and LoadBalancer. For each device, information such as IP address, hostname, category, and device type is returned.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
[
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "PaloAlto Firewall"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "ArubaOS-CX Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "Arista Data Center Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "HPE ArubaOS Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "PFSense"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Router",
        "DEVICETYPE": "Cisco 2900 IS Series"
    }
]
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="handlermmshortfall"></a>
## Handle RMM Shortfall

- **Endpoint**: `handleRMMShortfall`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/handleRMMShortfall`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#handlermmshortfall

This API is used only when NCM is used as addon in RMM Central. It is used to mark a device deleted, managed or unmanaged. In RMM we do not delete the devices in NCM directly as it doesn't sit well with RMM framework. So we mark them as deleted and then the framework takes care of the actual deletion.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/handleRMMShortfall?apiKey=********&DEVICE_IDS=[301,305,309]&OPERATION_TYPE="UNMANAGE"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_IDS | Unique identifiers of the resource that needs to be marked | JSONArray | - | No |
| RESOURCEID | This parameter is deprecated and will be removed in an upcoming release. It is not in use anymore. | JSONArray | - | No |
| OPERATION_TYPE | Status of the resource that needs to be marked, it can be DELETE, MANAGE or UNMANAGE | - | ^(DELETE\|MANAGE\|UNMANAGE)$ | No |

**範例回應** (HTTP 200)

```json
{"statusMsg": "The device handle RMM Shortfall process has been initiated successfully","isSuccess": true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicecount"></a>
## Get Device Count

- **Endpoint**: `getDeviceCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getDeviceCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicecount

This API is used to get the total number of Managed Devices available for an user.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getDeviceCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "count": 15
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletedevice"></a>
## Delete Device

- **Endpoint**: `deleteDevice`
- **Method**: `POST`
- **Path**: `/api/json/ncmdevice/deleteDevice`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#deletedevice

This API deletes the specified devices from NCM, removing all associated information such as configurations, drafts, credentials, hardware details, and more. Additionally, devices are deleted one by one in the backend, as removing large amounts of data such as configurations may take some time.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/deleteDevice?apiKey=********&DEVICE_IDS=[301,302]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_IDS | Resource ids of the devices | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "The device deletion process has been initiated successfully",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubapowersupplydetails"></a>
## Get Aruba Power Supply Details

- **Endpoint**: `getArubaPowerSupplyDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaPowerSupplyDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubapowersupplydetails

This API retrieves aruba device's power supply details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , power supply is hidden.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaPowerSupplyDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "J9829A",
                "INXXXF0XX",
                "Powered",
                "AC 120V/240V",
                "70",
                "1100"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "J9829A",
                "INXXXF0XX",
                "Powered",
                "AC 120V/240V",
                "76",
                "1100"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubamoduledetails"></a>
## Get Aruba Module Details

- **Endpoint**: `getArubaModuleDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaModuleDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubamoduledetails

This API retrieves aruba device's module details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , module is hidden.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaModuleDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                1,
                "10.5.X.X",
                "MM2",
                "HP J9827A Management Module 54XXX",
                "XX83G4XXXX",
                "Standby",
                "YES",
                "1"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "MM1",
                "HP J9827A Management Module 54XXX",
                "XX77GXXXX",
                "Active",
                "YES",
                "1"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubastackinfodetails"></a>
## Get Aruba Stack Info Details

- **Endpoint**: `getArubaCXStackInfo`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaCXStackInfo`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackinfodetails

This API retrieves aruba device's stack info details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , stack info is hidden.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaCXStackInfo?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "00010XXX-XXX65XXX",
                "XX:XX:73:XX:57:XX",
                "Ring",
                "Active",
                "26d 11h 2m",
                "KB.16.XX.XXXX"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubastackmemberdetails"></a>
## Get Aruba Stack Member Details

- **Endpoint**: `getArubaCXStackMemberDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaCXStackMemberDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackmemberdetails

This API retrieves aruba device's stack member details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , stack member is hidden.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaCXStackMemberDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                1,
                "10.5.X.X",
                "Fan Tray",
                "1/1",
                "JL66XX",
                "X751 FB Fan Tray",
                "XXX1KN9XXX",
                "1"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "Chassis",
                "1",
                "JL66XX",
                "XXXX 48-port 1GbE Class 4 PoE and 4-port ...",
                "XXXKN00XX",
                "3"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubatransceiverdetails"></a>
## Get Aruba Transceiver Details

- **Endpoint**: `getArubaTransceiverDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaTransceiverDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubatransceiverdetails

This API retrieves aruba device's transceiver details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , transceiver is hidden.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaTransceiverDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "1/A1",
                "XXX1KN9XXX",
                "JL66XX",
                "unsupported",
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getarubainventorydetails"></a>
## Get Aruba Inventory Details

- **Endpoint**: `getArubaInventoryDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmdevice/getArubaInventoryDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubainventorydetails

This API retrieves aruba device's inventory details.
This API is specific to devices running ArubaOS-CX firmware. For devices from other firmware , inventory is empty.

**範例 URL**

```
http://localhost:8060/api/json/ncmdevice/getArubaInventoryDetails?apiKey=********&deviceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device | long | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                1,
                "10.5.X.X",
                "Management Module",
                "1/1",
                "X0X3XX",
                "Management Module",
                "SXXXKMG0XX",
                "1"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "Chassis",
                "1",
                "XXX2XX",
                "6405 Chassis",
                "SXXXKM7XXX",
                "1"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
