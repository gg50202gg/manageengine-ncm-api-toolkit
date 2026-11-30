# NCM REST API — Settings

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html （76 個 API）

## 目錄

- [List Block Exclude Criteria](#listblockexcludecriteria) — `GET /api/json/ncmsettings/listAllBlockExcludeCriteria`
- [Primary Mail Setup Status](#primarymailsetupstatus) — `GET /api/json/ncmsettings/hasPrimaryMailSettings`
- [Execute Schedule](#executeschedule) — `POST /api/json/ncmsettings/runSchedule`
- [Get Syslog Blocked Ips](#getsyslogblockedips) — `GET /api/json/ncmsettings/getSysLogBlockedHosts`
- [Unblock Syslog Blocked Ips](#unblocksyslogblockedips) — `POST /api/json/ncmsettings/removeSysLogBlocedHosts`
- [List Configlets](#listconfiglets) — `GET /api/json/ncmsettings/listAllConfiglets`
- [Add Flow Configlet](#addflowconfiglet) — `POST /api/json/ncmsettings/addFlowConfiglets`
- [Get List of Flow Configlets](#getlistofflowconfiglets) — `GET /api/json/ncmsettings/addFlowConfigletsPreRender`
- [Get Flow Configlet Details](#getflowconfigletdetails) — `GET "http://localhost:8060/api/json/ncmsettings/getExportConfiglet`
- [Get Configlet Execution History](#getconfigletexecutionhistory) — `GET /api/json/ncmsettings/listExecutionHistory`
- [List All Schedules](#listallschedules) — `GET /api/json/ncmsettings/allSchedules`
- [List All Show Commands](#listallshowcommands) — `GET /api/json/ncmsettings/allshowCommands`
- [List Export Configuration Execution History](#listexportconfigurationexecutionhistory) — `GET /api/json/ncmsettings/exportConfigs`
- [List All Pending Requests](#listallpendingrequests) — `GET /api/json/ncmsettings/pendingRequests`
- [List All Approved Requests](#listallapprovedrequests) — `GET /api/json/ncmsettings/approvedRequests`
- [List All Rejected Requests](#listallrejectedrequests) — `GET /api/json/ncmsettings/rejectedRequests`
- [List Executable Approved Requests](#listexecutableapprovedrequests) — `GET /api/json/ncmsettings/getApprovedList`
- [List Label](#listlabel) — `GET /api/json/ncmsettings/labelList`
- [Get Schedule Execution History](#getscheduleexecutionhistory) — `GET /api/json/ncmsettings/getscheduleAudit`
- [List All Credential Profiles](#listallcredentialprofiles) — `GET /api/json/ncmsettings/credProfList`
- [Device CLI Configlet Result](#devicecliconfigletresult) — `GET /api/json/ncmsettings/detailedResult`
- [Device REST Configlet Result](#devicerestconfigletresult) — `GET /api/json/ncmsettings/NCMPopulateRestConfigletExecDetails`
- [List All SSH Key Profiles](#listallsshkeyprofiles) — `GET /api/json/ncmsettings/listNCMSSHKeys`
- [Associate Credentials](#associatecredentials) — `POST /api/json/ncmsettings/assocCredential`
- [Test Credentials](#testcredentials) — `GET /api/json/ncmsettings/saveandTestResult`
- [Edit Configlet](#editconfiglet) — `POST /api/json/ncmsettings/updateConfiglet`
- [Add Configlet](#addconfiglet) — `POST /api/json/ncmsettings/updateConfiglet`
- [Get SNMP Profile List](#getsnmpprofilelist) — `GET /api/json/ncmsettings/getSNMPProfiles`
- [List Supported Vendors](#listsupportedvendors) — `GET /api/json/ncmsettings/vendorList`
- [Get Device Type for Vendor](#getdevicetypeforvendor) — `GET /api/json/ncmsettings/deviceType`
- [Check DNS Resolution Status](#checkdnsresolutionstatus) — `POST /api/json/ncmsettings/checkDNSName`
- [Ping Device](#pingdevice) — `POST /api/json/ncmsettings/pingCheck`
- [Get Associated Credential](#getassociatedcredential) — `POST /api/json/ncmsettings/getCredentials`
- [Add Credential Profile](#addcredentialprofile) — `POST /api/json/ncmsettings/addSharedProfile`
- [Get Credetial Profile Info](#getcredetialprofileinfo) — `GET /api/json/ncmsettings/credentialPreRenders`
- [Edit Credential Profile](#editcredentialprofile) — `POST /api/json/ncmsettings/updateSharedProfile`
- [Get Configlet Pre Execution Details](#getconfigletpreexecutiondetails) — `GET /api/json/ncmsettings/exeTemplatePreRenders`
- [Get Configlet Details](#getconfigletdetails) — `GET /api/json/ncmsettings/configletPreRenders`
- [Delete Schedule Audit](#deletescheduleaudit) — `POST /api/json/ncmsettings/deleteScheduleAudit`
- [Delete Credential Profile](#deletecredentialprofile) — `POST /api/json/ncmsettings/deleteCredentials`
- [Add Label](#addlabel) — `POST /api/json/ncmsettings/addLabel`
- [Get Command Details](#getcommanddetails) — `GET /api/json/ncmsettings/commandPreRender`
- [List All Sysoids](#listallsysoids) — `GET /api/json/ncmsettings/allSysOID`
- [Execute Configlet](#executeconfiglet) — `POST /api/json/ncmsettings/execConfiglet`
- [Execute Flow Configlet](#executeflowconfiglet) — `POST /api/json/ncmsettings/exportFlowConfig`
- [CLI Configlet Execution Summary](#cliconfigletexecutionsummary) — `GET /api/json/ncmsettings/detailedExecResult`
- [Get Server Settings](#getserversettings) — `GET /api/json/ncmsettings/serverSettings`
- [Edit Server Settings](#editserversettings) — `POST /api/json/ncmsettings/updateServerSettings`
- [List Line Exclude Criteria](#listlineexcludecriteria) — `GET /api/json/ncmsettings/excludeCriteria`
- [Get Device Template Details](#getdevicetemplatedetails) — `GET /api/json/ncmsettings/getDeviceTemplateDetails`
- [Get SNMP Trap Settings](#getsnmptrapsettings) — `GET /api/json/ncmsettings/snmpTrapSettingsPreRender`
- [Get Custom Column](#getcustomcolumn) — `GET /api/json/ncmsettings/getCustColumns`
- [Get NCM Diff Limit](#getncmdifflimit) — `GET /api/json/ncmsettings/getNCMDiffLimit`
- [Delete Device Template](#deletedevicetemplate) — `POST /api/json/ncmsettings/deleteDeviceTemplate`
- [Get SSH Settings](#getsshsettings) — `GET /api/json/ncmsettings/getSSHSettings`
- [Get SCP Server Settings](#getscpserversettings) — `GET /api/json/ncmsettings/getSCPDetails`
- [Edit SCP Server Settings](#editscpserversettings) — `POST /api/json/ncmsettings/updateSCPDetails`
- [Edit SSH Settings](#editsshsettings) — `POST /api/json/ncmsettings/updateSSHSettings`
- [Get Nipper Execution Result](#getnipperexecutionresult) — `GET /api/json/ncmsettings/getNipperDetailedExecResult`
- [Add Discovered Devices](#adddiscovereddevices) — `POST /api/json/ncmsettings/addDiscoveredResources`
- [Get Discovery Status](#getdiscoverystatus) — `GET /api/json/ncmsettings/getDiscoveryStatus`
- [Get Discovery Detailed Report](#getdiscoverydetailedreport) — `GET /api/json/ncmsettings/getDiscoveryDetails`
- [Get ResourceIds for IPAddresses](#getresourceidsforipaddresses) — `GET /api/json/ncmsettings/getResourceIdsForIps`
- [Get Discovery Summary](#getdiscoverysummary) — `GET /api/json/ncmsettings/getDiscoverySummary`
- [Get Non Inventoried Devices](#getnoninventorieddevices) — `GET /api/json/ncmsettings/getNCMNonInventoriedDevices`
- [Get Probe Status](#getprobestatus) — `GET /api/json/ncmsettings/ncmeeGetProbeStatus`
- [List All Probes](#listallprobes) — `GET /api/json/ncmsettings/ncmeeListProbes`
- [Get ProbeId For Device](#getprobeidfordevice) — `GET /api/json/ncmsettings/ncmeeGetProbeForDevice`
- [Get Probe Details for Device](#getprobedetailsfordevice) — `GET /api/json/ncmsettings/ncmeeGetProbeDetailsForDevice`
- [Get Personality Vendor List](#getpersonalityvendorlist) — `GET /api/json/ncmsettings/getNewDeviceTemplate`
- [Get Device Template Name](#getdevicetemplatename) — `GET /api/json/ncmsettings/getDeviceTemplateName`
- [Sync Service Now Devices](#syncservicenowdevices) — `POST /api/json/ncmsettings/syncServiceNowDevicesWithNCM`
- [List All Vendors](#listallvendors) — `GET /api/json/ncmsettings/vendorMap`
- [Vendorwise Configlets](#vendorwiseconfiglets) — `GET /api/json/ncmsettings/getConfiglet`
- [Vendorwise Devices](#vendorwisedevices) — `GET /api/json/ncmsettings/getDevicesforVendor`
- [Add Device](#adddevice) — `POST /api/json/ncmsettings/addDevice`

<a id="listblockexcludecriteria"></a>
## List Block Exclude Criteria

- **Endpoint**: `listAllBlockExcludeCriteria`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/listAllBlockExcludeCriteria`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listblockexcludecriteria

Provides the list of all block exclude criteria configured

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/listAllBlockExcludeCriteria?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEBlockExcludeCriteriaList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMBlockExcludeCriteria__CRITERIANAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMBlockExcludeCriteria__CRITERIANAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMBlockExcludeCriteria__CRITERIANAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMBlockExcludeCriteria__CRITERIANAME, Column Index: NCMBlockExcludeCriteria__CRITERIANAME, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceTemplate__DISPLAYNAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMBlockExcludeCriteria__MATCH_FROM, Column Index: NCMBlockExcludeCriteria__BLOCK_START_CRITERIA, Sortable: Yes, Search: Yes
- Column Value: NCMBlockExcludeCriteria__MATCH_TO, Column Index: NCMBlockExcludeCriteria__BLOCK_END_CRITERIA, Sortable: Yes, Search: Yes
- Column Value: NCMBlockExcludeCriteria__BLOCK_CONDITION_CRITERIA, Column Index: NCMBlockExcludeCriteria__BLOCK_CONDITION_CRITERIA, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "2",
  "page": 1,
  "rows": [
    {
      "id": 4,
      "cell": [
        4,
        "Fortigate Exclude Certificate",
        "FortiGate Firewall",
        ".*BEGIN CERTIFICATE.*",
        ".*END CERTIFICATE.*",
        "NONE",
        ""
      ]
    },
    {
      "id": 5,
      "cell": [
        5,
        "Exclude shutdown interfaces",
        "Cisco ACE Module",
        "interface.*",
        "!",
        "Block Should Contain : shutdown",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="primarymailsetupstatus"></a>
## Primary Mail Setup Status

- **Endpoint**: `hasPrimaryMailSettings`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/hasPrimaryMailSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#primarymailsetupstatus

Checks whether Mail Configuration is set up or not

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/hasPrimaryMailSettings?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "hasMailServerSettings": false
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executeschedule"></a>
## Execute Schedule

- **Endpoint**: `runSchedule`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/runSchedule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeschedule

Execute a particular schedule manually

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/runSchedule?apiKey=********&scheduleIds=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| scheduleIds | Unique Id of the schedule that needs to executed | JSONArray | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Selected task will run shortly. Please go to Schedule Audit to check the results",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getsyslogblockedips"></a>
## Get Syslog Blocked Ips

- **Endpoint**: `getSysLogBlockedHosts`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getSysLogBlockedHosts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsyslogblockedips

Lists the set of devices whose syslogs are dropped for specific period of time

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getSysLogBlockedHosts?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DESysLogBlockedHostList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = SyslogBlockedHosts__HOSTNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = SyslogBlockedHosts__HOSTNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"SyslogBlockedHosts__HOSTNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: SyslogBlockedHosts__HOSTNAME, Column Index: SyslogBlockedHosts__HOSTNAME, Sortable: Yes, Search: Yes
- Column Value: SyslogBlockedHosts__ALLOWEDTIME, Column Index: SyslogBlockedHosts__ALLOWEDTIME, Sortable: Yes, Search: No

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
        "10.5.x.x",
        "2025-11-03 16:59:27"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="unblocksyslogblockedips"></a>
## Unblock Syslog Blocked Ips

- **Endpoint**: `removeSysLogBlocedHosts`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/removeSysLogBlocedHosts`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#unblocksyslogblockedips

Unblocks the devices so that their syslog messages can be processed for information

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/removeSysLogBlocedHosts?apiKey=********&HOSTID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| HOSTID | List of device's Ids that needs to be unblocked | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Selected hosts removed from blocked list successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listconfiglets"></a>
## List Configlets

- **Endpoint**: `listAllConfiglets`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/listAllConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listconfiglets

Provides the list of all configlet scripts available

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/listAllConfiglets?apiKey=********&DEVICETEMPLATEID=63&FILTER_TYPE=FLOW&INCLUDE_FLOW_CONFILGETS=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | ID of the device template - Provide device template id if want to see only the configlets associated to that specific device template | long | - | No |
| FILTER_TYPE | Value is given as 'PROMATE' to get the list of configlets that are associated with any of the device templates.<br>Value is given as 'FLOW' to get the list of flow configlets that are used in NetFlow Analyzer. | - | ^(PROMOTE\|FLOW)$ | No |
| INCLUDE_FLOW_CONFILGETS | If wants to get the list of flow configlets that are used in 'Netflow Analyzer' along with NCM configlets set as 'true' | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEConfigletsList,DEFilteredConfigletsList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMTemplate__OWNER_NAME, Column Index: NCMTemplate__OWNER_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__LAST_MODIFIED_TIME, Column Index: NCMTemplate__LAST_MODIFIED_TIME, Sortable: Yes, Search: No
- Column Value: NCMTemplate__TEMPLATE_TYPE, Column Index: NCMTemplate__TEMPLATE_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__VENDOR_NAME, Column Index: NCMTemplate__VENDOR_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMTag__TAGNAME, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "7",
  "page": 1,
  "rows": [
    {
      "id": 6,
      "cell": [
        6,
        "Alaxala_Enable_Change_detection",
        "Forward syslog messages to syslog server, applicable for Alaxala 5400 devices",
        "system",
        "[NA]",
        "COMMAND_LINE_MODE",
        "Alaxala",
        "",
        "COMMAND_LINE_MODE"
      ]
    },
    {
      "id": 8,
      "cell": [
        8,
        "AlliedTelesis_87XX_Disable_Change_detection",
        "Disable syslog for AlliedTelesis CenterCom 87XX",
        "system",
        "[NA]",
        "COMMAND_LINE_MODE",
        "AlliedTelesis",
        "",
        "COMMAND_LINE_MODE"
      ]
    },
    {
      "id": 7,
      "cell": [
        7,
        "AlliedTelesis_87XX_Enable_Change_detection",
        "Forward syslog messages to syslog server, applicable for AlliedTelesis CenterCom 87XX",
        "system",
        "[NA]",
        "COMMAND_LINE_MODE",
        "Allied Telesis",
        "",
        "COMMAND_LINE_MODE"
      ]
    },
    {
      "id": 41,
      "cell": [
        41,
        "Catalyst_6500_CatOS",
        "Flow Export command for Catalyst 6500 Model CatOS 6504_E,6513,6509,6506",
        "system",
        "[NA]",
        "COMMAND_LINE_MODE",
        "Cisco",
        "",
        "COMMAND_LINE_MODE"
      ]
... (截斷，完整共 105 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addflowconfiglet"></a>
## Add Flow Configlet

- **Endpoint**: `addFlowConfiglets`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/addFlowConfiglets`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addflowconfiglet

Adds one or more flow configlets to a specified device template

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addFlowConfiglets?apiKey=********&TEMPLATE_ID=[201,202,203]&DEVICETEMPLATEID=63
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TEMPLATE_ID | List of unique identifiers of the configlet template to be added. | JSONArray | - | yes |
| DEVICETEMPLATEID | Unique identifier of the device template to which the configlet will be added. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Flow Configlets Added Successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getlistofflowconfiglets"></a>
## Get List of Flow Configlets

- **Endpoint**: `addFlowConfigletsPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/addFlowConfigletsPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getlistofflowconfiglets

Provides pre-rendered conifglet details for a specified device template. The API lists all available configlets and identifies which flow configlets are currently associated with the selected device template, allowing users to preview configlets before applying them.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addFlowConfigletsPreRender?apiKey=********&DEVICETEMPLATEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | Unique identifier of the device template for which pre-rendered flow configlet information needs to be fetched. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "customTemplateMap": {
    "38": "Cisco_4000_4500_FlowExport",
    "39": "Catalyst_4500_FlowExport",
    "40": "Catalyst_6500_FlowExport",
    "41": "Catalyst_6500_CatOS",
    "42": "Cisco_3850_FlowExport",
    "43": "Cisco_CommonFlexible_FlowExport",
    "44": "CiscoASR1000_FlowExport",
    "45": "CiscoASR_12K_9K_FlowExport",
    "46": "Cisco3750_3560_FlowExport",
    "47": "CiscoASA_FlowExport"
  },
  "customTemplateSelMap": {
    "48": "Fortigate_FireWall_FlowExport",
    "49": "Juniper_ESeries_sFlowExport",
    "50": "Huawei_NetStream_FlowExport",
    "51": "FoundarySwitch_FlowExport"
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getflowconfigletdetails"></a>
## Get Flow Configlet Details

- **Endpoint**: `getExportConfiglet`
- **Method**: `GET`
- **Path**: `"http://localhost:8060/api/json/ncmsettings/getExportConfiglet`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getflowconfigletdetails

Retrieves the flow export configlets for a specific device. The API fetches all flow configlets associated with the device template to which the device belongs, along with their content, providing a preview before they are uploaded to the device.

**範例 URL**

```
"http://localhost:8060/api/json/ncmsettings/getExportConfiglet?apiKey=********&deviceId=1001&IF_NAMES=["GigabitEthernet0/1","GigabitEthernet0/2"]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| deviceId | Resource id of the device to which the flow configlet needs to applied | long | - | yes |
| IF_NAMES | Interface Names for Flow Export | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
  "configlets": [
    {
      "Description": "Flow Export command for All Cisco IOS Router",
      "TemplateName": "CiscoRouter_FlowExport",
      "Id": 35,
      "TemplateType": "COMMAND_LINE_MODE",
      "TemplateContents": "Config tnip flow-export destination 10.5.X.X 8080nnip flow-export source 10.5.X.Xnip flow-export version 5nip flow-export version 5 origin-asnip flow-cache timeout active 1nip flow-cache timeout inactive 15nSnmp-server ifindex persistnexit"
    },
    {
      "Description": "Flow Export command for Cisco",
      "TemplateName": "Cisco_CommonFlexible_FlowExport",
      "Id": 43,
      "TemplateType": "COMMAND_LINE_MODE",
      "TemplateContents": "config tnflow exporter NFAexporterndestination 10.5.X.Xnsource 10.5.X.Xnexport-protocol version-9ntransport udp 8080ntemplate data timeout 60nexitnnflow monitor NFAmonitornrecord netflow-originalnexporter NFAexporterncache timeout active 60ncache timeout inactive 15nexit"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigletexecutionhistory"></a>
## Get Configlet Execution History

- **Endpoint**: `listExecutionHistory`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/listExecutionHistory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletexecutionhistory

Provides a summary of past configlet executions, helping track when and where each configlet was applied and its execution status.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/listExecutionHistory?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEHistoryList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMScriptExecution__TEMPLATE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMScriptExecution__TEMPLATE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMScriptExecution__TEMPLATE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMScriptExecution__TEMPLATE_NAME, Column Index: NCMScriptExecution__TEMPLATE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMBulkExecution__STATUS, Column Index: NCMBulkExecution__STATUS, Sortable: Yes, Search: Yes
- Column Value: NCMBulkExecution__START_TIME, Column Index: NCMBulkExecution__START_TIME, Sortable: Yes, Search: No
- Column Value: NCMBulkExecution__LOGIN_NAME, Column Index: NCMBulkExecution__LOGIN_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMBulkExecution__CR_ID, Column Index: NCMBulkExecution__CR_ID, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 6,
  "records": "6",
  "page": 1,
  "rows": [
    {
      "id": 58211,
      "cell": [
        58211,
        "Test Script",
        "COMPLETED",
        "Oct 31, 2025 00:01 AM",
        "userxxx",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58211"
      ]
    },
    {
      "id": 58210,
      "cell": [
        58210,
        "Test Script",
        "COMPLETED",
        "Oct 31, 2025 00:00 AM",
        "userxxx",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58210"
      ]
    },
    {
      "id": 58209,
      "cell": [
        58209,
        "Cisco_Show_Version_Script",
        "COMPLETED",
        "Oct 30, 2025 17:13 PM",
        "operator",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58209"
      ]
    },
    {
      "id": 58208,
      "cell": [
        58208,
        "Cisco_Show_Version_Script",
        "COMPLETED",
        "Oct 30, 2025 13:30 PM",
        "operator",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58208"
      ]
    },
    {
      "id": 58207,
      "cell": [
        58207,
        "Upgrade Cisco Stack Switch",
        "COMPLETED",
        "Oct 28, 2025 10:50 AM",
        "admin",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58207"
      ]
    },
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallschedules"></a>
## List All Schedules

- **Endpoint**: `allSchedules`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/allSchedules`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallschedules

Provides a list of all schedules that have been configured for automated or timed operations.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/allSchedules?apiKey=********&taskType=Configuration%20Backup
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| taskType | Specifies the task name to filter and return only the schedules configured to perform that task. | - | ^(Configuration Backup\|Compliance Check\|Sync Configuration\|Report Generation\|Custom Template\|Configuration Review\|Device Discovery)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEAllSchedulesList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: Schedule__SCHEDULE_NAME, Column Index: Schedule__SCHEDULE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMSchedule__TASK_TYPE, Column Index: NCMSchedule__TASK_TYPE, Sortable: Yes, Search: Yes
- Column Value: Scheduled_Task__ADMIN_STATUS, Column Index: Scheduled_Task__ADMIN_STATUS, Sortable: Yes, Search: No
- Column Value: Task_Input__SCHEDULE_TIME, Column Index: Task_Input__SCHEDULE_TIME, Sortable: Yes, Search: No
- Column Value: NCMSchedule__RECURRENCE_TYPE, Column Index: NCMSchedule__RECURRENCE_TYPE, Sortable: Yes, Search: Yes
- Column Value: AaaLogin__NAME, Column Index: AaaLogin__NAME, Sortable: Yes, Search: Yes
- Column Value: NCMSchedule__LAST_MODIFIED_BY, Column Index: NCMSchedule__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes
- Column Value: Actions, Column Index: Actions, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "6",
  "page": 1,
  "rows": [
    {
      "Status": "",
      "Description": "",
      "ProductType": "NCM",
      "Time": "Nov 05, 2025 09:00 AM",
      "typeid": "Configuration Backup",
      "id": 49,
      "cell": [
        49,
        "Example Daily Config Backup",
        "Configuration Backup",
        3,
        "Nov 05, 2025 09:00 AM",
        "Daily",
        "admin",
        "[NA]",
        "",
        false
      ],
      "ScheduleName": "Example Daily Config Backup"
    },
    {
      "Status": "",
      "Description": "",
      "ProductType": "NCM",
      "Time": "Nov 02, 2025 09:00 AM",
      "typeid": "Configuration Backup",
      "id": 50,
      "cell": [
        50,
        "Example Weekly Config Backup",
        "Configuration Backup",
        4,
        "Nov 02, 2025 09:00 AM",
        "Weekly",
        "admin",
        "[NA]",
        "",
        false
      ],
      "ScheduleName": "Example Weekly Config Backup"
    },
    {
      "Status": "",
      "Description": "",
      "ProductType": "NCM",
      "Time": "Nov 01, 2025 09:00 AM",
      "typeid": "Report Generation",
      "id": 73,
      "cell": [
        73,
        "Example Startup-Running Conflict report",
        "Report Generation",
        4,
        "Nov 01, 2025 09:00 AM",
... (截斷，完整共 133 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallshowcommands"></a>
## List All Show Commands

- **Endpoint**: `allshowCommands`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/allshowCommands`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallshowcommands

Provides a complete list of all show commands that can be executed on supported devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/allshowCommands?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEShowCommandsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMShowCommands__COMMAND_ALIAS<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMShowCommands__COMMAND_ALIAS<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMShowCommands__COMMAND_ALIAS","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMShowCommands__COMMAND_ALIAS, Column Index: NCMShowCommands__COMMAND_ALIAS, Sortable: Yes, Search: Yes
- Column Value: NCMShowCommands__SHOW_COMMAND, Column Index: NCMShowCommands__SHOW_COMMAND, Sortable: Yes, Search: Yes
- Column Value: NCMVendor__DISPLAYNAME, Column Index: NCMVendor__DISPLAYNAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 3,
  "records": "3",
  "page": 1,
  "rows": [
    {
      "id": 73,
      "cell": [
        73,
        "show version",
        "/system resource print",
        "Mikrotik",
        ""
      ]
    },
    {
      "id": 63,
      "cell": [
        63,
        "ati5",
        "ati5",
        "Digi",
        ""
      ]
    },
    {
      "id": 51,
      "cell": [
        51,
        "bigpipe platform",
        "bigpipe platform",
        "F5",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listexportconfigurationexecutionhistory"></a>
## List Export Configuration Execution History

- **Endpoint**: `exportConfigs`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/exportConfigs`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listexportconfigurationexecutionhistory

Provides a record of past Export Configuration operations, including execution details and status

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/exportConfigs?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEExportConfigList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMDisasterExecAudit__START_TIME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMDisasterExecAudit__START_TIME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMDisasterExecAudit__START_TIME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMDisasterExecAudit__START_TIME, Column Index: NCMDisasterExecAudit__START_TIME, Sortable: Yes, Search: No
- Column Value: NCMDisasterExecAudit__END_TIME, Column Index: NCMDisasterExecAudit__END_TIME, Sortable: Yes, Search: No
- Column Value: NCMDisasterExecAudit__EXECUTION_TYPE, Column Index: NCMDisasterExecAudit__EXECUTION_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMDisasterExecAudit__STATUS, Column Index: NCMDisasterExecAudit__STATUS, Sortable: Yes, Search: Yes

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
        "Nov 03, 2025 17:34 PM",
        "Nov 03, 2025 17:34 PM",
        "MANUAL",
        "SUCCESS"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallpendingrequests"></a>
## List All Pending Requests

- **Endpoint**: `pendingRequests`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/pendingRequests`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallpendingrequests

Provides the list of pending device configuration change requests available for approval from administrator

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/pendingRequests?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEPendingRequestList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = id<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = id<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"id","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: id, Column Index: id, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequest__REQUEST_TYPE, Column Index: NCMApprovalRequest__REQUEST_TYPE, Sortable: Yes, Search: Yes
- Column Value: AaaLogin__NAME, Column Index: AaaLogin__NAME, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequest__ANNOTATION, Column Index: NCMApprovalRequest__ANNOTATION, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequest__CREATED_TIME, Column Index: NCMApprovalRequest__CREATED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "2",
  "page": 1,
  "rows": [
    {
      "id": 23101,
      "cell": [
        23101,
        "Label Upload",
        "Operator_XXXX",
        "No Comment Available",
        "Oct 30, 2025 12:45 PM"
      ]
    },
    {
      "id": 22801,
      "cell": [
        22801,
        "Version Upload",
        "operator",
        "No Comment Available",
        "Oct 14, 2025 13:59 PM"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallapprovedrequests"></a>
## List All Approved Requests

- **Endpoint**: `approvedRequests`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/approvedRequests`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallapprovedrequests

Provides the list of device configuration change requests approved by administrator and got executed

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/approvedRequests?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEApprovedRequestList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMApprovalRequestAudit__REQUEST_ID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMApprovalRequestAudit__REQUEST_ID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMApprovalRequestAudit__REQUEST_ID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: reqId, Column Index: NCMApprovalRequestAudit__REQUEST_ID, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__REQUEST_TYPE, Column Index: NCMApprovalRequestAudit__REQUEST_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__REQUESTED_USER, Column Index: NCMApprovalRequestAudit__REQUESTED_USER, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__APPROVED_USER, Column Index: NCMApprovalRequestAudit__APPROVED_USER, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__CREATED_TIME, Column Index: NCMApprovalRequestAudit__CREATED_TIME, Sortable: Yes, Search: No
- Column Value: NCMApprovalRequestAudit__APPROVED_TIME, Column Index: NCMApprovalRequestAudit__APPROVED_TIME, Sortable: Yes, Search: No
- Column Value: NCMApprovalRequestAudit__APPROVAL_ANNOTATION, Column Index: NCMApprovalRequestAudit__APPROVAL_ANNOTATION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "4",
  "page": 1,
  "rows": [
    {
      "id": 3602,
      "cell": [
        3602,
        "Custom Template Upload",
        "test@test.com",
        "admin@test.com",
        "Mar 20, 2019 18:49 PM",
        "Jun 18, 2019 14:26 PM",
        " Request Run At 06/18/2019, 17 : 30"
      ]
    },
	{
      "id": 5705,
      "cell": [
        5705,
        "Scheduled Custom Template Upload",
        "operator-xxx",
        "admin",
        "Mar 03, 2020 17:47 PM",
        "Mar 03, 2020 17:47 PM",
        "No Comment Available"
      ]
    },
    {
      "id": 1503,
      "cell": [
        1503,
        "Draft Upload",
        "operator-yyy",
        "admin",
        "Oct 12, 2018 11:18 AM",
        "Oct 12, 2018 11:19 AM",
        "No Comment Available"
      ]
    },
    {
      "id": 301,
      "cell": [
        301,
        "Draft Upload",
        "operator-xxx",
        "admin",
        "Jun 12, 2018 21:24 PM",
        "Jun 12, 2018 21:25 PM",
        "approve"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallrejectedrequests"></a>
## List All Rejected Requests

- **Endpoint**: `rejectedRequests`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/rejectedRequests`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallrejectedrequests

Provides the list of device configuration change requests rejected by the administrator

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/rejectedRequests?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DERejectedRequestList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMApprovalRequestAudit__REQUEST_ID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMApprovalRequestAudit__REQUEST_ID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMApprovalRequestAudit__REQUEST_ID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: reqId, Column Index: NCMApprovalRequestAudit__REQUEST_ID, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__REQUEST_TYPE, Column Index: NCMApprovalRequestAudit__REQUEST_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__REQUESTED_USER, Column Index: NCMApprovalRequestAudit__REQUESTED_USER, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__APPROVED_USER, Column Index: NCMApprovalRequestAudit__APPROVED_USER, Sortable: Yes, Search: Yes
- Column Value: NCMApprovalRequestAudit__CREATED_TIME, Column Index: NCMApprovalRequestAudit__CREATED_TIME, Sortable: Yes, Search: No
- Column Value: NCMApprovalRequestAudit__APPROVED_TIME, Column Index: NCMApprovalRequestAudit__APPROVED_TIME, Sortable: Yes, Search: No
- Column Value: NCMApprovalRequestAudit__APPROVAL_ANNOTATION, Column Index: NCMApprovalRequestAudit__APPROVAL_ANNOTATION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "5",
  "page": 1,
  "rows": [
    {
      "id": 17701,
      "cell": [
        17701,
        "Version Upload",
        "operator",
        "admin",
        "Oct 14, 2025 15:46 PM",
        "Oct 28, 2025 16:20 PM",
        "No Comment Available"
      ]
    },
    {
      "id": 16810,
      "cell": [
        16810,
        "Draft Upload",
        "user-operator",
        "admin",
        "Nov 19, 2024 03:40 AM",
        "Nov 26, 2024 10:23 AM",
        "No Comment Available"
      ]
    },
    {
      "id": 16806,
      "cell": [
        16806,
        "Custom Template Upload",
        "operator",
        "admin",
        "Sep 23, 2024 11:25 AM",
        "Nov 26, 2024 10:23 AM",
        "No Comment Available"
      ]
    },
    {
      "id": 16805,
      "cell": [
        16805,
        "REST API Configlet Upload",
        "operator-Rest",
        "admin",
        "Oct 23, 2024 11:08 AM",
        "Nov 26, 2024 10:23 AM",
        "No Comment Available"
      ]
    },
    {
      "id": 16804,
      "cell": [
        16804,
        "Draft Upload",
        "operator",
        "admin",
... (截斷，完整共 67 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listexecutableapprovedrequests"></a>
## List Executable Approved Requests

- **Endpoint**: `getApprovedList`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getApprovedList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listexecutableapprovedrequests

Provides the list of device configuration change requests that are approved and available for execution

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getApprovedList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEExecutableRequestList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMApprovalRequest__REQUEST_ID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMApprovalRequest__REQUEST_ID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMApprovalRequest__REQUEST_ID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: request_id, Column Index: NCMApprovalRequest__REQUEST_ID, Sortable: Yes, Search: Yes
- Column Value: req_oper, Column Index: NCMApprovalRequestAudit__REQUEST_TYPE, Sortable: Yes, Search: Yes
- Column Value: login_name, Column Index: NCMApprovalRequestAudit__REQUESTED_USER, Sortable: Yes, Search: Yes
- Column Value: approved_user, Column Index: NCMApprovalRequestAudit__APPROVED_USER, Sortable: Yes, Search: Yes
- Column Value: created_time, Column Index: NCMApprovalRequestAudit__CREATED_TIME, Sortable: Yes, Search: No
- Column Value: approved_time, Column Index: NCMApprovalRequestAudit__APPROVED_TIME, Sortable: Yes, Search: No
- Column Value: approval_comments, Column Index: NCMApprovalRequestAudit__APPROVAL_ANNOTATION, Sortable: Yes, Search: Yes
- Column Value: Actions, Column Index: Actions, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "created_time": "Oct 14, 2025 14:00 PM",
      "approved_user": "user-xxx",
      "req_oper": "Version Upload",
      "login_name": "operator",
      "approval_comments": "No Comment Available",
      "approved_time": "Oct 30, 2025 12:49 PM",
      "id": 2702,
      "reqId": 22802
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listlabel"></a>
## List Label

- **Endpoint**: `labelList`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/labelList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listlabel

Provides the list of labels available which we can use to categorize or tag configurations

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/labelList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DELabelsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMLabel__LABEL_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMLabel__LABEL_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMLabel__LABEL_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMLabel__LABEL_NAME, Column Index: NCMLabel__LABEL_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMLabel__DESCRIPTION, Column Index: NCMLabel__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "2",
  "page": 1,
  "rows": [
    {
      "id": 1,
      "cell": [
        1,
        "BASELINE",
        "This label marks the stable configuration of a device",
        "/apiclient/fluidicv2/img/ncm/icon_assoconfig.gif",
        ""
      ]
    },
    {
      "id": 301,
      "cell": [
        301,
        "Stable Configs",
        "Stable configuration",
        "/apiclient/fluidicv2/img/ncm/icon_assoconfig.gif",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getscheduleexecutionhistory"></a>
## Get Schedule Execution History

- **Endpoint**: `getscheduleAudit`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getscheduleAudit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getscheduleexecutionhistory

Provides a list of previously executed schedules along with their execution details and status

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getscheduleAudit?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEScheduleAudit<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = Schedule_Audit__SCHEDULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = Schedule_Audit__SCHEDULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"Schedule_Audit__SCHEDULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: Schedule_Audit__SCHEDULE_NAME, Column Index: Schedule_Audit__SCHEDULE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMScheduleResultAudit__LOGIN_NAME, Column Index: NCMScheduleResultAudit__LOGIN_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMScheduleResultAudit__INVOKED_BY, Column Index: NCMScheduleResultAudit__INVOKED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMSchedule__TASK_TYPE, Column Index: NCMSchedule__TASK_TYPE, Sortable: Yes, Search: Yes
- Column Value: Schedule_Audit__SCHEDULE_START_TIME, Column Index: Schedule_Audit__SCHEDULE_START_TIME, Sortable: Yes, Search: No
- Column Value: NCMScheduleResultAudit__SCHEDULE_END_TIME, Column Index: NCMScheduleResultAudit__SCHEDULE_END_TIME, Sortable: Yes, Search: No
- Column Value: NCMScheduleResultAudit__SCHEDULE_RUNNING_STATUS, Column Index: NCMScheduleResultAudit__SCHEDULE_RUNNING_STATUS, Sortable: Yes, Search: Yes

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
        "Example Daily Config Backup",
        "admin",
        "Configuration Backup",
        "Nov 03, 2025 13:32 PM",
        "Nov 03, 2025 13:33 PM",
        4,
        4,
        49,
        "COMPLETED",
        "https://192.80.xx.xx:8066/schedule_results/backup/Result_44_Nov_3_13_32_04.html",
        "COMPLETED",
        false
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallcredentialprofiles"></a>
## List All Credential Profiles

- **Endpoint**: `credProfList`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/credProfList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallcredentialprofiles

Provides the list of credential profiles configured

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/credProfList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DECredProfList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMSharedProfile__PROFILENAME, Column Index: NCMSharedProfile__PROFILENAME, Sortable: Yes, Search: Yes
- Column Value: NCMSharedProfile__DESCRIPTION, Column Index: NCMSharedProfile__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMTag__TAGNAME, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "id": 301,
      "cell": [
        301,
        "Cisco140",
        "For Cisco 140 Device",
        "images/icon_refresources.gif",
        "",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecliconfigletresult"></a>
## Device CLI Configlet Result

- **Endpoint**: `detailedResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/detailedResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicecliconfigletresult

Provides the execution results of a configlet on a specified device, including status, output, and any errors encountered during execution.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/detailedResult?apiKey=********&resourceId=305&executionId=6
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Unique identifier of the device for which the configlet execution result needs to be retrieved. | long | - | yes |
| executionId | Unique identifier of the execution whose result needs to be retrieved. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "Status": "SUCCESS",
  "pdfUrl": "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=6&RESOURCE_ID=305",
  "ResourceName": "10.5.X.X",
  "TemplateName": "Show Version Script",
  "ExecutionMode": "Script Execution Mode",
  "InvokedOn": "Nov 4, 2025 11:47 AM",
  "COMMAND_RESPONSE": [
    {
      "DEVICE_RESPOSE": [""],
      "commandClassCode": "green_Code",
      "COMMAND": "terminal length 0",
      "responseClassCode": "grey_Code"
    },
    {
      "DEVICE_RESPOSE": ["CiscoRouter140#"],
      "commandClassCode": "green_Code",
      "COMMAND": "show version",
      "responseClassCode": "grey_Code"
    },
    {
      "DEVICE_RESPOSE": [
        "Cisco IOS Software, C2951 Software (C2951-UNIVERSALK9-M), Version 15.4(3)M5, RELEASE SOFTWARE (fc1)",
        "Technical Support: http://www.cisco.com/techsupport",
        "Copyright (c) 1986-2016 by Cisco Systems, Inc.",
        "Compiled Tue 09-Feb-16 05:48 by prod_rel_team",
        "ROM: System Bootstrap, Version 15.0(1r)M6, RELEASE SOFTWARE (fc1)",
        "CiscoRouter140 uptime is 2 weeks, 3 days, 20 hours, 16 minutes",
        "System returned to ROM by reload at 11:52:08 UTC Fri Oct 17 2025",
        "System image file is flash0:c2951-universalk9-mz.SPA.154-3.M5.bin",
        "Last reload type: Normal Reload",
        "Last reload reason: Reload Command",
        "This product contains cryptographic features and is subject to United",
        "States and local country laws governing import, export, transfer and",
        "use. Delivery of Cisco cryptographic products does not imply",
        "third-party authority to import, export, distribute or use encryption.",
        "Importers, exporters, distributors and users are responsible for",
        "compliance with U.S. and local country laws. By using this product you",
        "agree to comply with applicable laws and regulations. If you are unable",
        "to comply with U.S. and local laws, return this product immediately.",
        "A summary of U.S. laws governing Cisco cryptographic products may be found at:",
        "http://www.cisco.com/wwl/export/crypto/tool/stqrg.html",
        "If you require further assistance please contact us by sending email to",
        "export@cisco.com.",
        "Cisco CISCO2951/K9 (revision 1.1) with 487424K/36864K bytes of memory.",
        "Processor board ID FGL153210AY",
        "3 Gigabit Ethernet interfaces",
        "1 terminal line",
        "DRAM configuration is 72 bits wide with parity enabled.",
        "255K bytes of non-volatile configuration memory.",
        "250880K bytes of ATA System CompactFlash 0 (Read/Write)",
        "License Info:",
        "License UDI:",
        "-------------------------------------------------",
        "Device#t PIDtttSN",
        "-------------------------------------------------",
        "*1 t CISCO2951/K9 FGL153210AY",
        "Technology Package License Information for Module:'c2951'",
        "------------------------------------------------------------------------",
        "Technology Technology-package Technology-package",
... (截斷，完整共 77 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicerestconfigletresult"></a>
## Device REST Configlet Result

- **Endpoint**: `NCMPopulateRestConfigletExecDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/NCMPopulateRestConfigletExecDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicerestconfigletresult

This API is used to fetch the detailed result of any rest configlet that has been executed

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/NCMPopulateRestConfigletExecDetails?apiKey=********&resourceId=1&executionId=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Unique identifier of the device for which the configlet execution result needs to be retrieved. | long | - | yes |
| executionId | Unique identifier of the execution whose result needs to be retrieved.<br>Please use the ncmconfiglets/getRESTConfigletHistory API to get the list of execution id. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "Status": "SUCCESS",
  "Action": "Add",
  "OperationName": "IP Prefix List",
  "ResourceName": "2.2.2.2",
  "postJSONData": {
    "ip_prefix_list": "test",
    "seqno": "1.1.1.1",
    "prefix": "1.1.1.1",
    "filterType": "deny"
  },
  "InvokedOn": "Nov 20, 2025 12:46 PM",
  "OPERATIONID": 36,
  "BackupEnabled": true,
  "ApiUrl": "command-api",
  "RequestType": "POST",
  "pdfUrl": "&CUSTOMIZE_DATA_VIEWNAME=RestApiCustomTemplateResultView&EXECUTION_ID=1&RESOURCE_ID=1",
  "restConfigletDetails": {
    "executionDetails": {
      "parameterGroups": [
        {
          "groupName": "Basic",
          "paramGroupId": 91,
          "showHeader": false,
          "paramGroupOrder": 1,
          "paramList": [
            {
              "paramOrder": 1,
              "dataType": "STRING",
              "paramLevel": 1,
              "paramName": "ip_prefix_list",
              "required": true,
              "loadui": true,
              "paramType": "JSON_PARAM",
              "help": "Prefix list name.",
              "isUserInput": true,
              "readonly": false,
              "paramDisplayName": "Prefix List Name",
              "paramId": 614,
              "category": "VALUE"
            },
            {
              "paramOrder": 2,
              "dataType": "STRING",
              "paramLevel": 1,
              "paramName": "seqno",
              "required": true,
              "loadui": true,
              "paramType": "JSON_PARAM",
              "help": "Unique sequence number",
              "isUserInput": true,
              "readonly": false,
              "paramDisplayName": "Sequence",
              "paramId": 615,
              "category": "VALUE"
            },
            {
              "paramOrder": 3,
              "defaultValue": "permit",
              "dataType": "SWITCH",
... (截斷，完整共 143 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallsshkeyprofiles"></a>
## List All SSH Key Profiles

- **Endpoint**: `listNCMSSHKeys`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/listNCMSSHKeys`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallsshkeyprofiles

Retrieves all SSH private key profiles used for connecting to network devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/listNCMSSHKeys?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DENCMSSHKeyList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMSSHPrivPubKeys__KEYNAME, Column Index: NCMSSHPrivPubKeys__KEYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMSSHPrivPubKeys__FINGERPRINT, Column Index: NCMSSHPrivPubKeys__FINGERPRINT, Sortable: Yes, Search: Yes
- Column Value: NCMSSHPrivPubKeys__COMMENTS, Column Index: NCMSSHPrivPubKeys__COMMENTS, Sortable: Yes, Search: Yes
- Column Value: NCMSSHPrivPubKeys__LOGIN_ID, Column Index: NCMSSHPrivPubKeys__LOGIN_ID, Sortable: Yes, Search: No
- Column Value: NCMTag__TAGNAME, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: NCMSSHPrivPubKeys__CREATED_TIME, Column Index: NCMSSHPrivPubKeys__CREATED_TIME, Sortable: Yes, Search: No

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
        "DSA Profile",
        "SHA256:9GSYT+9/G53iEdtmuEvfxBRHwNgcpRyu/RaAHS93CC0",
        "secret",
        "admin",
        "",
        "images/icon_refresources.gif",
        "Nov 04, 2025 11:26 AM"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="associatecredentials"></a>
## Associate Credentials

- **Endpoint**: `assocCredential`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/assocCredential`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#associatecredentials

Associates the network devices with their respective credentials. We use two modes of authentication.
1. SSH Key-Based Authentication
2. Password Based Authentication
You can also associate profiles created instead of providing complete credentials directly.
Password Based Authentication works with both SSH & Telnet connections.
In addition SNMP Connections and Rest API based connections are also supported. You can associate SNMP Profiles to enable SNMP communication with the network device or provide Rest API credentials to perform api based operations.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/assocCredential?apiKey=aa969becbd20e6bd8a2d4cca602aab42&protocolCombinationList=SSH&SSH_LOGINNAME=ncm&SSH_PASSWORD=use7*r&SSH_PROMPT=>&SSH_ENABLEPASSWORD=pass@w0rd&SSH_ENABLEPROMPT=%23&authMode=password&BACKUP_STATUS=true&RESOURCEID_LIST=6008
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| authMode | Type of authentication to access the device . It can be either "SSH Key-Based" or "Password Based" | - | ^(sshKey\|password)$ | No |
| SSH_PRIVATEKEYID | SSH Key Name of SSH Key Profile | - | [p{L}p{N}-_s]+ | No |
| UPDATE_TYPE | @Depcricated : Ignore this param | - | ^(UPDATE)$ | No |
| BACKUP_STATUS | Set as 'true', if wants to trigger Backup operation automatically once credential is applied | boolean | - | No |
| TEST_CRED | Set as 'true', if wants to test the provided credential's validity before triggering backup | boolean | - | No |
| RESOURCEID_LIST | List of Resource Ids - List of device's unique id for which the credential needs to be applied | - | ((d+)(,d+)*) | yes |
| SNMP_PROFILELIST | SNMP Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| SNMP_VERSION | SNMP Version - Provide value as 3 for SNMP V3,1 for SNMP V1&V2C | - | ^(0\|1\|3)$ | No |
| SNMP_PORT | Port over which we need to communicate with SNMP | - | ^([1-9][0-9]{0,3}\|[1-5][0-9]{4}\|6[0-4][0-9]{3}\|65[0-4][0-9]{2}\|655[0-2][0-9]\|6553[0-5])$ | No |
| SNMP_READCOMMUNITY | Similar to password. Provides only read access using SNMP | String | - | No |
| SNMP_WRITECOMMUNITY | Similar to password. Provides read-write access using SNMP | String | - | No |
| SNMP_USERNAME | Username to enable secure communication with device. Mandatory if going to associate SNMP V3 Profile | String | - | No |
| SNMP_CONTEXTNAME | Name of the context which you want to read or write using SNMP | String | - | No |
| SNMP_AUTHPROTOCOL | Authentication algorithm used to verify identity (20=None, 21=MD5 and 22=SHA) | - | ^(20\|21\|22)$ | No |
| SNMP_AUTHPASSWORD | Password used with Auth Protocol to authenticate snmp user | String | - | No |
| SNMP_PRIVPROTOCOL | Encryption alogorithm to be used on SNMP data (49=AES 128, 50=DES and 51=None) | - | ^(49\|50\|51)$ | No |
| SNMP_PRIVPASSWORD | Password used for encryption. Mandatory if SNMP Priv Protocol is provided with a value | String | - | No |
| SNMP_NATIP | @Depcricated : Ignore this param | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | No |
| TELNET_PROFILELIST | Telnet Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| TELNET_LOGINNAME | Username of the network device for Telnet Connection | String | - | No |
| TELNET_PASSWORD | Password of the network device for Telnet Connection | String | - | No |
| TELNET_PROMPT | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| TELNET_ENABLEUSERNAME | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| TELNET_ENABLEPASSWORD | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| TELNET_ENABLEPROMPT | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| TELNET_NATIP | @Depcricated : Ignore this param | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | No |
| TELNET_PORT | Port to which we need to establish Telnet Connection | - | ^([1-9][0-9]{0,3}\|[1-5][0-9]{4}\|6[0-4][0-9]{3}\|65[0-4][0-9]{2}\|655[0-2][0-9]\|6553[0-5])$ | No |
| TELNET_LOGINPROMPT | Provide what the device prompts when it requests for username (eg : login: or :) | String | - | No |
| TELNET_PASSWORDPROMPT | Provide what the device prompts when it requests for password(eg : password: or :) | String | - | No |
| TELNET_ENABLEUSERNAMEPROMPT | Provide what the device prompts when it requests for "Enable Username" (eg : username: or :) | String | - | No |
| TELNET_ENABLEPASSWORDPROMPT | Provide what the device prompts when it requests for "Enable Password" (eg : password: or :) | String | - | No |
| TELNET_ENABLEPASSWORDTYPE | Type of Enable Password the device expects. There are 3 types<br>1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password<br>2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials<br>3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| SSH_PROFILELIST | SSH Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| SSH_LOGINNAME | Username of the network device for SSH Connection | String | - | No |
| SSH_PASSWORD | Password of the network device for SSH Connection | String | - | No |
| SSH_PROMPT | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| SSH_ENABLEUSERNAME | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| SSH_ENABLEPASSWORD | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| SSH_ENABLEPROMPT | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| SSH_NATIP | @Depcricated : Ignore this param | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | No |
| SSH_PORT | Port to which we need to establish SSH Connection | - | ^([1-9][0-9]{0,3}\|[1-5][0-9]{4}\|6[0-4][0-9]{3}\|65[0-4][0-9]{2}\|655[0-2][0-9]\|6553[0-5])$ | No |
| SSH_LOGINPROMPT | Provide what the device prompts when it requests for username (eg : login: or :) | String | - | No |
| SSH_PASSWORDPROMPT | Provide what the device prompts when it requests for password(eg : password: or :) | String | - | No |
| SSH_ENABLEUSERNAMEPROMPT | Provide what the device prompts when it requests for "Enable Username" (eg : username: or :) | String | - | No |
| SSH_ENABLEPASSWORDPROMPT | Provide what the device prompts when it requests for "Enable Password" (eg : password: or :) | String | - | No |
| SSH_ENABLEPASSWORDTYPE | Type of Enable Password the device expects. There are 3 types<br>1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password<br>2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials<br>3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| protocolCombinationList | Connection Type - SSH or Telnet or SNMP or Rest API.<br>Value can also be the combination with transfer protocols like Telnet-Tftp or SSH - SCP or SSH - Sftp or SNMP - Tfrp | - | ^(TELNET\|TELNET - TFTP\|SSH\|SSH - TFTP\|SSH - SCP\|SSH - SFTP\|SNMP - TFTP\|REST API)$ | No |
| REST_API_PARAMS | This is an optional JSONArray to save the REST Credentials of the device into DB.<br>It is a JSONArray of Objects where each object contains three keys as follows:<br>name: String<br>value: String<br>isPassword: boolean | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Credential values have been updated successfully",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="testcredentials"></a>
## Test Credentials

- **Endpoint**: `saveandTestResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/saveandTestResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#testcredentials

Saves the Credential and Validates. Once connection with network device is established we execute configuration backup for either startup or running to verify execution

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/saveandTestResult?apiKey=********&RESOURCEID=101&BACKUP_STATUS=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Resource id - Unique Id of the device for which we need to validate credentials | long | - | yes |
| BACKUP_STATUS | If set as 'true', backup will be triggered automatically if validation is successfull | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
  "CREDENTIAL_VALUES": {
    "Login Prompt": ":",
    "Password Prompt": ":",
    "Enable Password": "",
    "Port": "22",
    "Enable Prompt": "",
    "Enable Password Prompt": ":",
    "Prompt": ">|#",
    "Login Name": "sriv",
    "Password": "**********"
  },

  "RESPONSE_MAP": {
    "2": "nCiscoRouter140#",
    "4": "nUsing 55403 out of 262136 bytes, uncompressed size=277529 bytesnUncompressed configuration from 55403 bytes to 277529 bytesn!n! Last configuration change at 10:14:10 UTC Mon Nov 3 2025 by srivn!nversion 15.4nno service padnservice tcp-keepalives-innservice timestamps debug datetime localtime show-timezonen...ntransport input nonen!nscheduler allocate 20000 1000n!nendnnCiscoRouter140#"
  },

  "EXECUTION_STATUS": true,
  "BACKUP_OPERATION_AVAILABLE": true,
  "CREDENTIAL_UPDATED": true,
  "PING_AVAILABILITY": true,
  "TESTING_SUPPORTED": true,
  "PROTOCOL_USED": "SSH",
  "EXECUTION_RESULT": false,
  "RESOURCENAME": "10.5.X.X",
  "OPERATION_STATUS": true,

  "exeResultMap": {
    "USERINPUT_MAP": {
      "{UserInput:scp_password}": "SCPDeviceExpert",
      "{UserInput:ABSOLUTE_FILE_NAME}": "/home/test/hari/NCM_ESS_RESTAPIDOCUMENTATION/OpManager/tftp_files/305_ConfigFile.txt",
      "{UserInput:fileFormat}": "Text",
      "{UserInput:syslog_server_detail}": "allip",
      "{UserInput:scp_server_status}": "startscp",
      "{UserInput:EnablePrompt}": ">|#",
      "{UserInput:RndNo}": "758827516",
      "{UserInput:LogLevel}": "INFO",
      "{UserInput:file_name}": "305_ConfigFile.txt",
      "{UserInput:scp_username}": "deviceexpert",
      "{UserInput:syslog_server_status}": "startsyslog",
      "{UserInput:PMP_ServerPort}": "80",
      "{UserInput:tftp_server_address}": "10.5.X.X",
      "{UserInput:PMP_ServerName}": "",
      "{UserInput:tftp_server_detail}": "allip",
      "{UserInput:EnablePasswordPrompt}": ":",
      "{UserInput:PMP_AuthToken}": "",
      "{UserInput:scp_server_address}": "10.5.X.X",
      "{UserInput:PMP_EnableSync}": "off",
      "{UserInput:syslog_server_address}": "10.5.X.X",
      "{UserInput:Prompt}": ">|#",
      "{UserInput:ftp_server_address}": "10.5.X.X",
      "{UserInput:UploadAudit}": "true",
      "{UserInput:scp_server_detail}": "allip",
      "{UserInput:tftp_server_status}": "starttftp",
      "{UserInput:EnablePassword}": ""
    },

    "TASK_HANDLING": true,
    "IS_ITERATIVE": false,
... (截斷，完整共 91 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editconfiglet"></a>
## Edit Configlet

- **Endpoint**: `updateConfiglet`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateConfiglet`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editconfiglet

Updates the existing configlet template with changes if any

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateConfiglet?apiKey=********&TEMPLATE_ID=6&DESCRIPTION=Enable%20Change%20Detection&CONTENTS=enable%20change%20detection&TEMPLATE_TYPE=COMMAND_LINE_MODE&NAME=Alaxala_Enable_Change_Detection&DEVICETEMPLATEID=63&VENDOR_NAME=Alaxala&TAG_ID=10&BACKUP_BEFORE_TEMPLATE=false&BACKUP_AFTER_TEMPLATE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DESCRIPTION | Purpose of configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| CONTENTS | Configlet script which needs to applied on network devices | String | - | No |
| TEMPLATE_TYPE | Type of configlet script. It can be one of the following:<br>1. COMMAND_LINE_MODE - It is a simple "Script Execution Mode" configlet. Provide content the same way it is applied on a network device.<br>2. ADVANCED_COMMAND_LINE_MODE - In this mode, you can set timeout, delay, command prompts, and also configure conditional configlet execution.<br>3. TFTP_FILE_TRANSFER_MODE - As the name suggests, the content is uploaded as a file to the target network device. | - | ^(COMMAND_LINE_MODE\|TFTP_FILE_TRANSFER_MODE\|ADVANCED_COMMAND_LINE_MODE)$ | yes |
| TEMPLATE_ID | Unique Id of the configlet which you need to edit. It is mandatory for updating an existing configlet | long | - | No |
| BACKUP_BEFORE_TEMPLATE | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations before applying the configlet on device. | boolean | - | No |
| BACKUP_AFTER_TEMPLATE | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations after applying the configlet on device | boolean | - | No |
| NAME | Name of the Configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| DEVICETEMPLATEID | ID of the device template to which the configlet needs to be associated, so that the configlet will be available in device snapshot page | long | - | No |
| VENDOR_NAME | Name of the vendor to which this configlet is applicable | - | ^([p{L}p{N}+_s()-])+$ | No |
| TAG_ID | ID of the tag to which this configlet is associated | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Custom template Upload Image to Switch created successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addconfiglet"></a>
## Add Configlet

- **Endpoint**: `updateConfiglet`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateConfiglet`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addconfiglet

Adds the new configlet template that needs to be applied to devices

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateConfiglet?apiKey=********&DESCRIPTION=Enable%20Change%20Detection&CONTENTS=enable%20change%20detection&TEMPLATE_TYPE=COMMAND_LINE_MODE&NAME=Alaxala_Enable_Change_Detection&DEVICETEMPLATEID=63&VENDOR_NAME=Alaxala&TAG_ID=10&BACKUP_BEFORE_TEMPLATE=false&BACKUP_AFTER_TEMPLATE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DESCRIPTION | Purpose of configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| CONTENTS | Configlet script which needs to applied on network devices | String | - | No |
| TEMPLATE_TYPE | Type of configlet script. It can be one of the following:<br>1. COMMAND_LINE_MODE - It is a simple "Script Execution Mode" configlet. Provide content the same way it is applied on a network device.<br>2. ADVANCED_COMMAND_LINE_MODE - In this mode, you can set timeout, delay, prompts for commands to be executed, and also configure conditional configlet execution.<br>3. TFTP_FILE_TRANSFER_MODE - As the name suggests, the content is uploaded as a file to the target network device. | - | ^(COMMAND_LINE_MODE\|TFTP_FILE_TRANSFER_MODE\|ADVANCED_COMMAND_LINE_MODE)$ | yes |
| BACKUP_BEFORE_TEMPLATE | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations before applying the configlet on device. | boolean | - | No |
| BACKUP_AFTER_TEMPLATE | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations after applying the configlet on device | boolean | - | No |
| NAME | Name of the Configlet | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| DEVICETEMPLATEID | ID of the device template to which the configlet needs to be associated, so that the configlet will be available in device snapshot page | long | - | No |
| VENDOR_NAME | Name of the vendor to which this configlet is applicable | - | ^([p{L}p{N}+_s()-])+$ | No |
| TAG_ID | ID of the tag to which this configlet is associated | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Custom template Alaxala_Enable_Change_detection updated successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getsnmpprofilelist"></a>
## Get SNMP Profile List

- **Endpoint**: `getSNMPProfiles`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getSNMPProfiles`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmpprofilelist

Provides the list of snmp profiles and their unique IDs available

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getSNMPProfiles?apiKey= ********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
 "profiles": [
 {
 "profileName": "Snmp_Public",
 "profileID": "1"
 },
 {
 "profileName": "Snmp_Test",
 "profileID": "601"
 }
 ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listsupportedvendors"></a>
## List Supported Vendors

- **Endpoint**: `vendorList`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/vendorList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listsupportedvendors

List All Vendors Supported by NCM

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/vendorList?apiKey= ********&IS_PRERENDER=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IS_PRERENDER | If set as 'true', deviceType of first vendor on list and custom column names will be provided<br>If set as 'false' or not provided , only vendor list will be fetched | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
 "COLUMN_NAME2": "Custom Column 2",
 "COLUMN_NAME3": "Custom Column 3",
 "deviceTypes": [
 "3Com 4200G Series Switch",
 "3Com 4500 Series Switch",
 "3Com 5500 Series Switch",
 "3Com Menu Based Switches"
 ],
 "COLUMN_NAME1": "Custom Column 1",
 "Vendor": [
 {
 "DisplayName": "HPE (3Com)",
 "Name": "3Com"
 },
 {
 "DisplayName": "A10Networks",
 "Name": "A10Networks"
 },
 {
 "DisplayName": "Acme Packet",
 "Name": "AcmePacket"
 },
 {
 "DisplayName": "Adtran",
 "Name": "Adtran"
 },
 {
 "DisplayName": "ADVA",
 "Name": "ADVA"
 },
 {
 "DisplayName": "Alaxala",
 "Name": "Alaxala"
 },
 {
 "DisplayName": "Alcatel",
 "Name": "Alcatel"
 },
 {
 "DisplayName": "Allied Telesis",
 "Name": "AlliedTelesis"
 },
 {
 "DisplayName": "Anritsu",
 "Name": "Anritsu"
 },
 {
 "DisplayName": "Antaira",
 "Name": "Antaira"
 },
 {
 "DisplayName": "NetScout (Arbornetworks)",
 "Name": "Arbornetworks"
 },
 {
 "DisplayName": "Arista",
 "Name": "Arista"
 },
 {
... (截斷，完整共 493 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicetypeforvendor"></a>
## Get Device Type for Vendor

- **Endpoint**: `deviceType`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/deviceType`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetypeforvendor

List All Device Type Supported for Particular Vendor

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/deviceType?apiKey= ********&VENDOR_NAME=Adtran
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VENDOR_NAME | Name of the vendor | - | ^([p{L}p{N}+_s()-])+$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
 "deviceTypes": [
 "Adtran 800 Series Netvanta Router",
 "Adtran LAN Switch",
 "Adtran Netvanta Router"
 ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="checkdnsresolutionstatus"></a>
## Check DNS Resolution Status

- **Endpoint**: `checkDNSName`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/checkDNSName`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#checkdnsresolutionstatus

Checks whether DNS is Resolved or Not for the device

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/checkDNSName?apiKey= ********&IPADDRESS=xxx.xxx.xx.x
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IPADDRESS | IPAddress of the device | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | yes |

**範例回應** (HTTP 200)

```json
{
 "resolved": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="pingdevice"></a>
## Ping Device

- **Endpoint**: `pingCheck`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/pingCheck`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#pingdevice

Ping the particular device to check its reachability

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/pingCheck?apiKey=********&IPADDRESS=xxx.xxx.xx.x
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IPADDRESS | IPAddress of the device which needs to be verified for its reachability | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | yes |
| fromAddDevice | @Only for UI rendering : Set as 'true', if the request is from "Add Device" page | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
  "PING_STATUS": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getassociatedcredential"></a>
## Get Associated Credential

- **Endpoint**: `getCredentials`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/getCredentials`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getassociatedcredential

Provides the details on credentials that are applied manually to the devices and if credentials were applied via profile check "/ncmsettings/credentialPreRenders" api

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getCredentials?apiKey=********&resourceIds=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceIds | Unique identifier of the device. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "telnet_enableUserNamePrompt": ":",
  "snmp_writeCommunity": "",
  "snmp_contextName": "",
  "profile_telnet_loginName": true,
  "profile_snmp_userName": true,
  "profile_ssh_enablePasswordType": true,
  "ssh_loginPrompt": ":",
  "sshProfileName": "",
  "DOMINANT_PERS": "FortiGateFirewallVersion6",
  "telnet_enableUserName": "",
  "profile_telnet_enableUserName": true,
  "telnet_enableUserName_loaded_from_pam": false,
  "RESOURCEID_LIST": [
    2
  ],
  "telnet_port": "23",
  "ssh_enableUserName": "",
  "ssh_enablePasswordPrompt": ":",
  "ProtocolList": [
    "SSH",
    "SSH - TFTP",
    "TELNET",
    "TELNET - TFTP",
    "REST API"
  ],
  "SelectedProtocolList": "SSH",
  "profile_telnet_password": true,
  "snmp_authPassword": "",
  "profile_snmp_privProtocol": true,
  "ssh_enablePrompt": "",
  "profileDisplayList": [
    "Cisco140",
    "dsa",
    "Snmp_Public",
    "Snmp_Test",
    "Test"
  ],
  "snmp_version": "",
  "profile_telnet_enablePasswordType": true,
  "profile_ssh_enableUserName": true,
  "snmp_authProtocol": "",
  "profile_snmp_privPassword": true,
  "telnet_enablePasswordType": "",
  "ssh_loginName_loaded_from_pam": false,
  "profile_ssh_enablePassword": true,
  "ssh_enableUserName_loaded_from_pam": false,
  "telnet_loginName_loaded_from_pam": false,
  "ssh_port": "22",
  "profile_telnet_prompt": true,
  "telnet_enablePassword": "",
  "authMode": "password",
  "telnet_prompt": "",
  "telnet_loginName": "",
  "profile_snmp_writeCommunity": true,
  "ssh_passwordPrompt": ":",
  "profile_ssh_password": true,
  "telnet_enablePrompt": "",
  "sshKeyList": [
    "DSA Profile"
... (截斷，完整共 98 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addcredentialprofile"></a>
## Add Credential Profile

- **Endpoint**: `addSharedProfile`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/addSharedProfile`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addcredentialprofile

Add the credential profile. Credentials can be either for SNMP or Telnet or SSH Connections

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addSharedProfile?apiKey=********&IS_SNMP_PROFILE=true&PROFILENAME=Cisco_SNMP_Profile&snmp_port=161&snmp_version=3&snmp_username=admin&snmp_contextname=default&snmp_authprotocol=22&snmp_privprotocol=49&snmp_authpassword=password123&snmp_privpassword=secret456&snmp_readcommunity=public&snmp_writecommunity=writeonly&PROFILEDESCRIPTION=SNMP%20Profile%20for%20Cisco
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IS_SNMP_PROFILE | Set of 'true' if it is an SNMP profile | boolean | - | No |
| PROFILENAME | Name of the profile | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| snmp_port | Port over which we need to communicate with SNMP | int | - | No |
| snmp_version | SNMP Version - Provide value as 3 for SNMP V3,1 for SNMP V1&V2C | int | - | No |
| snmp_username | Username to enable secure communication with device. Mandatory if going to associate SNMP V3 Profile | String | - | No |
| snmp_contextname | Name of the context which you want to read or write using SNMP | String | - | No |
| snmp_authprotocol | Authentication algorithm used to verify identity (20=None, 21=MD5 and 22=SHA) | - | ^(20\|21\|22)$ | No |
| snmp_privprotocol | Encryption alogorithm to be used on SNMP data (49=AES 128, 50=DES and 51=None) | - | ^(49\|50\|51)$ | No |
| snmp_authpassword | Password used with Auth Protocol to authenticate snmp user | String | - | No |
| snmp_privpassword | Password used for encryption. Mandatory if SNMP Priv Protocol is provided with a value | String | - | No |
| snmp_readcommunity | Similar to password. Provides only read access using SNMP | String | - | No |
| snmp_writecommunity | Similar to password. Provides read-write access using SNMP | String | - | No |
| telnet_loginname | Username of the network device for Telnet Connection | String | - | No |
| telnet_password | Password of the network device for Telnet Connection | String | - | No |
| telnet_prompt | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| telnet_enableUserName | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| telnet_enablepassword | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| telnet_enablepasswordType | Type of Enable Password the device expects. There are 3 types:<br>1. enablePassword - Usual format where, once the enable command is entered, the device asks for enable username and password.<br>2. noEnablePassword - Directly enters privilege mode once the enable command is entered. The device will not prompt for any credentials.<br>3. emptyEnablePassword - Once the enable command is sent, the device prompts for a password, but no password needs to be provided. Privilege access is granted by simply pressing Enter. | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| telnet_enableprompt | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| ssh_loginname | Username of the network device for SSH Connection | String | - | No |
| ssh_password | Password of the network device for SSH Connection | String | - | No |
| ssh_prompt | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| ssh_enableUserName | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| ssh_enablepassword | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| ssh_enablepasswordType | Type of Enable Password the device expects. There are 3 types:<br>1. enablePassword - Usual format where once the enable command is entered, the device asks for enable username and password.<br>2. noEnablePassword - We directly enter into privilege mode once the enable command is entered. The device will not prompt for any credentials.<br>3. emptyEnablePassword - Once the enable command is sent, the device prompts for a password, but no password needs to be provided. Privilege access is obtained by simply pressing Enter. | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| ssh_enableprompt | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| PROFILEDESCRIPTION | Description on credential profile | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Credential profile Cisco140 has been added successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcredetialprofileinfo"></a>
## Get Credetial Profile Info

- **Endpoint**: `credentialPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/credentialPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcredetialprofileinfo

Provides the details of specific credential profile. We can fetch the details with either 'Profile Id' or 'Profile Name'

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/credentialPreRenders?apiKey=********&PROFILENAME=Cisco_SSH_Profile
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PROFILEID | ID of the credential profile | long | - | No |
| PROFILENAME | Name of the profile | - | ^([p{L}p{N}.!:@#$s-_\/',])+$ | No |

**範例回應** (HTTP 200)

```json
{
  "PROFILENAME": "Cisco SSH",
  "PROFILEDESCRIPTION": "",
  "PROFILEPROPERTIESMAP": {
    "SnmpPort": "161",
    "SSH_LoginName": "userTest",
    "PROFILENAME": "Cisco SSH",
    "TELNET_EnablePassword": "",
    "SSH_EnableUserName": "",
    "TELNET_EnablePrompt": "",
    "TELNET_Prompt": "",
    "TELNET_Password": "",
    "TELNET_EnablePasswordType": "enablePassword",
    "WriteCommunity": "",
    "ReadCommunity": "",
    "SSH_EnablePasswordType": "enablePassword",
    "TELNET_LoginName": "",
    "SnmpVersion": "0",
    "SSH_EnablePrompt": "#",
    "SSH_EnablePassword": "",
    "SSH_Prompt": ">|#",
    "TELNET_EnableUserName": "",
    "SSH_Password": "not_to_display"
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editcredentialprofile"></a>
## Edit Credential Profile

- **Endpoint**: `updateSharedProfile`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateSharedProfile`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editcredentialprofile

Update the particular credential profile

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateSharedProfile?apiKey=********&PROFILEID=101&IS_SNMP_PROFILE=true&PROFILENAME=Cisco_SNMP_Profile&snmp_port=161&snmp_version=3&snmp_username=admin&snmp_contextname=default&snmp_authprotocol=22&snmp_privprotocol=49&snmp_authpassword=password123&snmp_privpassword=secret456&snmp_readcommunity=public&snmp_writecommunity=writeonly&PROFILEDESCRIPTION=Updated%20SNMP%20Profile%20for%20Cisco
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PROFILEID | ID of the credential profile | long | - | yes |
| IS_SNMP_PROFILE | Set of 'true' if it is an SNMP profile | boolean | - | No |
| PROFILENAME | Name of the profile | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| snmp_port | Port over which we need to communicate with SNMP | int | - | No |
| snmp_version | SNMP Version - Provide value as 3 for SNMP V3,1 for SNMP V1&V2C | int | - | No |
| snmp_username | Username to enable secure communication with device. Mandatory if going to associate SNMP V3 Profile | String | - | No |
| snmp_contextname | Name of the context which you want to read or write using SNMP | String | - | No |
| snmp_authprotocol | Authentication algorithm used to verify identity (20=None, 21=MD5 and 22=SHA) | - | ^(20\|21\|22)$ | No |
| snmp_privprotocol | Encryption alogorithm to be used on SNMP data (49=AES 128, 50=DES and 51=None) | - | ^(49\|50\|51)$ | No |
| snmp_authpassword | Password used with Auth Protocol to authenticate snmp user | String | - | No |
| snmp_privpassword | Password used for encryption. Mandatory if SNMP Priv Protocol is provided with a value | String | - | No |
| snmp_readcommunity | Similar to password. Provides only read access using SNMP | String | - | No |
| snmp_writecommunity | Similar to password. Provides read-write access using SNMP | String | - | No |
| telnet_loginname | Username of the network device for Telnet Connection | String | - | No |
| telnet_password | Password of the network device for Telnet Connection | String | - | No |
| telnet_prompt | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| telnet_enableUserName | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| telnet_enablepassword | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| telnet_enablepasswordType | Type of Enable Password the device expects. There are 3 types<br>1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password<br>2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials<br>3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| telnet_enableprompt | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| ssh_loginname | Username of the network device for SSH Connection | String | - | No |
| ssh_password | Password of the network device for SSH Connection | String | - | No |
| ssh_prompt | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) | String | - | No |
| ssh_enableUserName | Username of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| ssh_enablepassword | Password of privilege command(eg: enable,clish,etc) if applicable for the network device | String | - | No |
| ssh_enablepasswordType | Type of Enable Password the device expects. There are 3 types<br>1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password<br>2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials<br>3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter | - | ^(enablePassword\|noEnablePassword\|emptyEnablePassword)$ | No |
| ssh_enableprompt | Prompt received from network device after successfull authentication of privilege command | String | - | No |
| PROFILEDESCRIPTION | Description of the credential profile | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Credential profile Cisco140 has been updated and the credential update process for the associated devices has been initiated successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigletpreexecutiondetails"></a>
## Get Configlet Pre Execution Details

- **Endpoint**: `exeTemplatePreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/exeTemplatePreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletpreexecutiondetails

Provides the necessary details needed to execute a specified configlet, allowing validation before actual execution.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/exeTemplatePreRenders?apiKey=********&TEMPLATE_ID=12
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TEMPLATE_ID | ID of the configlet | long | - | No |
| TEMPLATE_NAME | Specify the name of the template to be referenced. | - | ^([p{L}p{N}.!:@#$s-_\/',])+$ | No |
| IS_REMEDIATION | Indicates whether the template is used for remediation purposes. Set to true if the template performs corrective actions when a compliance rule fails on a device. This flag is used to render remediation configlets in the UI. | boolean | - | No |
| comprule_id | Identifier of the compliance rule associated with the remediation template. Used to render the remediation configlet linked to the corresponding rule in the UI. | long | - | No |
| policy_id | Specify the compliance policy id to which the rule with remediation template is associated. It is used to render remediation configlet associated with them in UI | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "templateType": "COMMAND_LINE_MODE",
  "IsDeviceGroupSelected": false,
  "LoginId": 1,
  "UnselectedHostMap": {
    "1": "10.5.x.x",
    "2": "10.5.x.x",
    "3": "10.5.x.x",
    "4": "10.5.x.x"
  },
  "TEMPLATE_VAR_LIST": [],
  "defaultParams": {
    "NETFLOW_IP": "10.5.x.x",
    "SERVER_IP": "10.5.x.x",
    "OPM_SERVER_IP": "10.5.x.x",
    "FWA_SYSLOG_PORT": 1514,
    "NCM_SERVER_IP": "10.5.x.x",
    "NCM_SYSLOG_PORT": 514,
    "NETFLOW_PORT": "9996"
  },
  "DeviceGroupMap": {
    "1": "All Devices Group",
    "2": "CiscoRouter Group",
    "3": "CiscoSwitch Group",
    "4": "Backup Failure Group"
  },
  "DeviceGroupDescriptionMap": {
    "1": "ncm.default_devicegroup.description",
    "2": "This device group contains all the cisco routers present in the inventory",
    "3": "This device group contains all the cisco switches present in the inventory",
    "4": "This device group contains all the cisco routers present in the inventory"
  },
  "templateId": 12,
  "vendorName": "All",
  "tagName": "Los Angeles",
  "SHOW_ADD_DEVICEGROUP_LINK": true,
  "TEMPLATE_CONTENTS": "show version",
  "BACKUP_BEFORE_TEMPLATE": true,
  "templateName": "Testing Script",
  "ConfigletTypes": {
    "ADVANCED_COMMAND_LINE_MODE": "Advanced Script Execution Mode",
    "COMMAND_LINE_MODE": "Script Execution Mode",
    "TFTP_FILE_TRANSFER_MODE": "File Transfer Mode"
  },
  "SelectedHostSortedMap": [],
  "commandLineMode": true,
  "BACKUP_AFTER_TEMPLATE": true,
  "TEMPLATE_TYPE": "Execute",
  "SelectedHostMap": {}
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigletdetails"></a>
## Get Configlet Details

- **Endpoint**: `configletPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/configletPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletdetails

This API fetches all necessary details and dependencies required to preview or validate the configlet content prior adding or editing it

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/configletPreRenders?apiKey=********&TEMPLATE_ID=8
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TEMPLATE_ID | Unique identifier of the configlet to be pre-rendered before editing. | long | - | No |
| DEVICETEMPLATEID | Unique identifier of the device template to which the configlet is associated | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "TEMPLATE_NAMES": [
    "Cisco_Syslog_Configurations",
    "SNMP_Disable",
    "Cisco_Change_Password_Script",
    "Cisco_PIX_ASA_7_x_Forward_Syslog_Script",
    "Cumulus VLAN Creation"
  ],
  "VendorName": "AlliedTelesis",
  "Description": "Disable syslog for AlliedTelesis CenterCom 87XX",
  "TemplateType": "COMMAND_LINE_MODE",
  "templateId": "8",
  "TemplateContents": "destroy log output=$logout_no",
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
      "DisplayName": "A10Networks",
      "Name": "A10Networks"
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
  "TemplateName": "AlliedTelesis_87XX_Disable_Change_detection",
  "LOGIN_NAME": "system"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletescheduleaudit"></a>
## Delete Schedule Audit

- **Endpoint**: `deleteScheduleAudit`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/deleteScheduleAudit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletescheduleaudit

Deletes a specific schedule audit entry

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/deleteScheduleAudit?apiKey=********&AUDIT_ID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| AUDIT_ID | Unique identifier of the schedule audit to be deleted. | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "The selected schedule audit records have been deleted successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletecredentialprofile"></a>
## Delete Credential Profile

- **Endpoint**: `deleteCredentials`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/deleteCredentials`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletecredentialprofile

Deletes a specific credential profile

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/deleteCredentials?apiKey=********&PROFILEID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PROFILEID | Unique identifier of the credential profile to be deleted. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Credential profile(s) have been removed successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addlabel"></a>
## Add Label

- **Endpoint**: `addLabel`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/addLabel`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addlabel

Adds a new label for configuration management. Labels help categorize or tag configurations for better organization and retrieval.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addLabel?apiKey=********&LABEL_NAME=Stable%20Configs&DESCRIPTION=Configuration%20proven%20stable%20in%20production
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| LABEL_NAME | Name of the label to be created. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | yes |
| DESCRIPTION | Description of the label to define its purpose or usage. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Label  Stable Configs has been added successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcommanddetails"></a>
## Get Command Details

- **Endpoint**: `commandPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/commandPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcommanddetails

Pre-renders the details of a show command before adding or updating it, allowing validation and preview

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/commandPreRender?apiKey=********&commandId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| commandId | Unique identifier of the show command to be pre-rendered. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "Command": "show version",
  "id": 5,
  "Vendor": 57,
  "vendors": [
    {
      "DisplayName": "HPE (3Com)",
      "id": 3
    },
	{
      "DisplayName": "Cisco",
      "id": 5
    },
    {
      "DisplayName": "XASJ",
      "id": 120
    },
    {
      "DisplayName": "Yamaha",
      "id": 31
    },
    {
      "DisplayName": "ZTE",
      "id": 54
    },
    {
      "DisplayName": "ZyXEL",
      "id": 99
    }
  ],
  "CommandAlias": "show version"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallsysoids"></a>
## List All Sysoids

- **Endpoint**: `allSysOID`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/allSysOID`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallsysoids

Retrieves a list of all standard SYSOID (System Object Identifiers)

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/allSysOID?apiKey=********&DEVICETEMPLATEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | ID of the device template whose SYSOID list is to be fetched. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DESysObjectIdList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMDeviceTemplate__DISPLAYNAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceSysOID__MODEL, Column Index: NCMDeviceSysOID__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceSysOID__SERIES, Column Index: NCMDeviceSysOID__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceSysOID__SYSOID, Column Index: NCMDeviceSysOID__SYSOID, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "9",
  "page": 1,
  "rows": [
    {
      "id": ".10.5.X.X.4.1.1010.5.X.X",
      "cell": [
        ".10.5.X.X.4.1.1010.5.X.X",
        "Avocent ACS",
        "acs8008",
        "ACS 8000",
        ".10.5.X.X.4.1.1010.5.X.X"
      ]
    },
    {
      "id": ".10.5.X.X.4.1.10418.16.2",
      "cell": [
        ".10.5.X.X.4.1.10418.16.2",
        "Avocent ACS",
        "6048",
        "ACS 6000",
        ".10.5.X.X.4.1.10418.16.2"
      ]
    },
    {
      "id": ".10.5.X.X.4.1.1010.5.X.X",
      "cell": [
        ".10.5.X.X.4.1.1010.5.X.X",
        "Avocent ACS",
        "6016",
        "ACS 6000",
        ".10.5.X.X.4.1.1010.5.X.X"
      ]
    },
    {
      "id": ".10.5.X.X.4.1.1010.5.X.X",
      "cell": [
        ".10.5.X.X.4.1.1010.5.X.X",
        "Avocent ACS",
        "6032",
        "ACS 6000",
        ".10.5.X.X.4.1.1010.5.X.X"
      ]
    },
    {
      "id": ".10.5.X.X.4.1.1010.5.X.X",
      "cell": [
        ".10.5.X.X.4.1.1010.5.X.X",
        "Avocent ACS",
        "6048",
        "ACS 6000",
        ".10.5.X.X.4.1.1010.5.X.X"
      ]
    },
    {
      "id": ".10.5.X.X.4.1.1010.5.X.X",
      "cell": [
        ".10.5.X.X.4.1.1010.5.X.X",
        "Avocent ACS",
... (截斷，完整共 97 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executeconfiglet"></a>
## Execute Configlet

- **Endpoint**: `execConfiglet`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/execConfiglet`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeconfiglet

Executes a specific configlet on the selected devices or device groups. The API allows setting pre/post backup preferences and defining script variables during execution.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/execConfiglet?apiKey=********&ComponentSelection=DeviceGroup&DEVICEGROUPSELECTION=14&TEMPLATE_ID=87&BACKUP_BEFORE_TEMPLATE=true&BACKUP_AFTER_TEMPLATE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICEGROUPSELECTION | Identifier of the selected device group on which the configlet should be executed.Applicable if "DeviceGroup" is provided | long | - | No |
| EXEC_TYPE | Use this parameter and set its value to "REMEDIATION" only when executing the configlet to resolve violations triggered by failed compliance rules. | - | ^(REMEDIATION_d+) | No |
| TEMPLATE_ID | Unique identifier of the configlet to be executed. | long | - | No |
| ComponentSelection | Mode of device selection. Choose either of the following<br>Device Group - If wants to execute configlet on a specific group of devices<br>SpecificDevice - If wants to execute configlet on specific set of devices | - | ^(DeviceGroup\|SpecificDevice)$ | No |
| SELECTEDDEVICES | List of resource Ids on the which configlet wants be executed. Applicable if "SpecificDevice" is provided | JSONArray | - | No |
| BACKUP_BEFORE_TEMPLATE | Indicates whether to perform a backup before executing the configlet | boolean | - | No |
| BACKUP_AFTER_TEMPLATE | Indicates whether to perform a backup after executing the configlet | boolean | - | No |
| VARIABLES | Defines variable names and their corresponding values used in the configlet script.<br>Format: {"variable1":"val1","variable2":"val2"}<br>Eg : {"logout_no","5"} | JSONObject | - | No |
| VAR_NAME | @Depricated param | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{
  "EXECUTION_ID": 8,
  "statusMsg": "Upload of template Cisco_Show_Version_Script to the selected device group is in progress",
  "downloadNeedsApproval": false,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="executeflowconfiglet"></a>
## Execute Flow Configlet

- **Endpoint**: `exportFlowConfig`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/exportFlowConfig`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeflowconfiglet

Executes the Flow Export Configlet, which is used to export configuration flows for the specified devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/exportFlowConfig?apiKey=********&RESOURCE_IDS=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCE_IDS | Resource ids of the devices | JSONArray | - | No |
| Configlets | Details of configlets that needs to be applied to the device. Json array should be in below format<br>[{"Id":"{{Configlet Id}}","TemplateContents": "{{Actual configlet script that needs to be applied}}","TemplateName":"{{Configlet Name}},"TemplateType":"{{Type of configlet . It can be COMMAND_LINE_MODE or ADVANCED_COMMAND_LINE_MODE or TFTP_FILE_TRANSFER_MODE}}","Description":"{{Description of the template}}"}] | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Upload of template CiscoRouter_FlowExport to the selected device(s) is in progress",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="cliconfigletexecutionsummary"></a>
## CLI Configlet Execution Summary

- **Endpoint**: `detailedExecResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/detailedExecResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#cliconfigletexecutionsummary

Retrieves detailed results of a specific configlet execution

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/detailedExecResult?apiKey=********&EXECUTION_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Unique identifier of the configlet execution whose details are to be retrieved. | long | - | yes |
| jqgrid_id | jqgrid_id = DEDetailedExecList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMBulkExecutionStatus__RESOURCENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMBulkExecutionStatus__RESOURCENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMBulkExecutionStatus__RESOURCENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMBulkExecutionStatus__RESOURCENAME, Column Index: NCMBulkExecutionStatus__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__OPERATIONSTATUS, Column Index: NCMOperationAudit__OPERATIONSTATUS, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__MESSAGE, Column Index: NCMOperationAudit__MESSAGE, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__EXECUTEDON, Column Index: NCMOperationAudit__EXECUTEDON, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "2",
  "page": 1,
  "rows": [
    {
      "id": 9006,
      "cell": [
        9006,
        "192.168.50.131",
        "192.168.50.131",
        "SUCCESS",
        "Script executed successfully",
        "Nov 10, 2025 10:35 AM",
        "[RESPONSE_START][RESPONSE_END][COMMAND_START]enable[COMMAND_END][RESPONSE_START]nPassword: [RESPONSE_END][COMMAND_START]**********[COMMAND_END][RESPONSE_START]nCISCO131#[RESPONSE_END][COMMAND_START]show version[COMMAND_END][RESPONSE_START]nCisco IOS Software, 2801 Software (C2801-ADVENTERPRISEK9-M), Version 15.1(3)T1, RELEASE SOFTWARE (fc2)nTechnical Support: http://www.cisco.com/techsupportnCopyright (c) 1986-2011 by Cisco Systems, Inc.nCompiled Sun 27-Mar-11 07:15 by prod_rel_teamnnROM: System Bootstrap, Version 12.4(13r)T, RELEASE SOFTWARE (fc1)nnCISCO131 uptime is 17 weeks, 6 days, 23 hours, 53 minutesnSystem returned to ROM by reload at 05:06:21 UTC Mon Jul 7 2025nSystem image file is flash:c2801-adventerprisek9-mz.151-3.T4.bin nLast reload type: Normal ReloadnnThis product contains cryptographic features and is subject to UnitednStates and local country laws governing import, export, transfer andnuse. Delivery of Cisco cryptographic products does not implynthird-party authority to import, export, distribute or use encryption.nImporters, exporters, distributors and users are responsible forncompliance with U.S. and local country laws. By using this product younagree to comply with applicable laws and regulations. If you are unablento comply with U.S. and local laws, return this product immediately.nnA summary of U.S. laws governing Cisco cryptographic products may be found at:nhttp://www.cisco.com/wwl/export/crypto/tool/stqrg.htmlnnIf you require further assistance please contact us by sending email tonexport@cisco.com.nnCisco 2801 (revision 6.0) with 241664K/20480K bytes of memory.nProcessor board ID FHK1112F402n2 FastEthernet interfacesn1 Virtual Private Network (VPN) Modulen3 DSPs, 40 Voice resourcesnDRAM configuration is 64 bits wide with parity disabled.n191K bytes of NVRAM.n62720K bytes of ATA CompactFlash (Read/Write)nnLicense Info:nnLicense UDI:n-------------------------------------------------nDevice#tPIDttSNn-------------------------------------------------n*0tCISCO2801tFHK1112F402nnConfiguration register is 0x2142nnCISCO131#[RESPONSE_END]",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58215&RESOURCE_ID=9006",
        ""
      ]
    },
    {
      "id": 60304,
      "cell": [
        60304,
        "192.126.50.140",
        "192.126.50.140",
        "FAILURE",
        "Failure occured during the operation execution",
        "Nov 10, 2025 10:35 AM",
        "[RESPONSE_START][RESPONSE_END][COMMAND_START]Device response not available.[COMMAND_END]",
        "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=58215&RESOURCE_ID=60304",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getserversettings"></a>
## Get Server Settings

- **Endpoint**: `serverSettings`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/serverSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getserversettings

Fetches pre-rendered details of current server settings such as TFTP, SCP, and SYSLOG configurations

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/serverSettings?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "THREAD_COUNT": "20",
  "syslogServerDetail": "allip",
  "SCP_ADDRESS": "172.24.138.26",
  "SYSLOG_SERVER_STATUS": "startsyslog",
  "TFTP_ADDRESS": "172.24.138.26",
  "SCP_SERVER_STATUS": "startscp",
  "TFTP_SERVER_STATUS": "starttftp",
  "SYSLOG_PORT": [
    "519",
    "514"
  ],
  "SYSLOG_ADDRESS": "172.24.138.26",
  "SCP_RUNNING": true,
  "scpServerDetail": "allip",
  "SYSLOG_RUNNING": true,
  "isScpPwdChanged": true,
  "tftpServerDetail": "allip",
  "TFTP_RUNNING": true,
  "LOCALHOST": "localhost (172.24.138.26)",
  "SERVER_ADDR": [
    "192.168.217.1",
    "192.168.114.1"
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editserversettings"></a>
## Edit Server Settings

- **Endpoint**: `updateServerSettings`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateServerSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editserversettings

Updates the existing server configuration settings including TFTP, SCP, and SYSLOG servers

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateServerSettings?apiKey=********&TFTP_COMBO_IP=allip&TFTP_BOX_VISIBLE=192.168.1.10&TFTP_BOX_HIDDEN=192.168.1.11&TFTP_OPERATIONS=starttftp&SCP_COMBO_IP=localhost&SCP_BOX_VISIBLE=192.168.1.12&SCP_BOX_HIDDEN=192.168.1.13&SCP_OPERATIONS=startscp&SYSLOG_COMBO_IP=192.168.1.14&SYSLOG_BOX_VISIBLE=192.168.1.15&SYSLOG_BOX_HIDDEN=192.168.1.16&SYSLOG_OPERATIONS=startsyslog&SYSLOG_PORT=514,515&THREAD_COUNT=10
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TFTP_COMBO_IP | IP address for TFTP operations (supports allip, localhost, or specific IP). | - | ^((allip\|localhost)\|(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))$ | yes |
| TFTP_BOX_VISIBLE | IP address of the visible TFTP interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| TFTP_BOX_HIDDEN | IP address of the hidden TFTP interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| TFTP_OPERATIONS | Specifies the operation to perform on the TFTP server. Valid values are:<br>* starttftp — to start the TFTP server<br>* stoptftp — to stop the TFTP server | - | ^(starttftp\|stoptftp)$ | yes |
| SCP_COMBO_IP | IP address for SCP operations (supports allip, localhost, or specific IP). | - | ^((allip\|localhost)\|(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))$ | yes |
| SCP_BOX_VISIBLE | IP address of the visible SCP interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| SCP_BOX_HIDDEN | IP address of the hidden SCP interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| SCP_OPERATIONS | Specifies the operation to perform on the SCP server. Valid values are:<br>* startscp — to start the SCP server<br>* stopscp — to stop the SCP server | - | ^(startscp\|stopscp)$ | yes |
| SYSLOG_COMBO_IP | IP address for SYSLOG operations (supports allip, localhost, or specific IP). | - | ^((allip\|localhost)\|(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))$ | yes |
| SYSLOG_BOX_VISIBLE | IP address of the visible SYSLOG interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| SYSLOG_BOX_HIDDEN | IP address of the hidden SYSLOG interface. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | yes |
| SYSLOG_OPERATIONS | Specifies the operation to perform on the Syslog server. Valid values are:<br>* startsyslog — to start the Syslog server<br>* stopsyslog — to stop the Syslog server | - | ^(startsyslog\|stopsyslog)$ | yes |
| SYSLOG_PORT | Port(s) to be used for SYSLOG communication. Supports comma-separated values. | - | ^(6553[0-5]\|655[0-2][0-9]\|65[0-4][0-9]{2}\|6[0-4][0-9]{3}\|[1-5][0-9]{4}\|[1-9][0-9]{1,3}\|[0-9])(,(6553[0-5]\|655[0-2][0-9]\|65[0-4][0-9]{2}\|6[0-4][0-9]{3}\|[1-5][0-9]{4}\|[1-9][0-9]{1,3}\|[0-9]))*$ | yes |
| THREAD_COUNT | Number of threads to be used for ncm server operations. | int | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Configuration changes updated successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listlineexcludecriteria"></a>
## List Line Exclude Criteria

- **Endpoint**: `excludeCriteria`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/excludeCriteria`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listlineexcludecriteria

Retrieves a list of all custom exclusion criteria configured

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/excludeCriteria?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEExcludeCriteriaList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMPersonality__DISPLAYNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMPersonality__DISPLAYNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMPersonality__DISPLAYNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: CustExcludeCriteria__CRITERIA, Column Index: CustExcludeCriteria__CRITERIA, Sortable: Yes, Search: Yes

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
        "FortiOS Device",
        ".*set ENC pass.*",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicetemplatedetails"></a>
## Get Device Template Details

- **Endpoint**: `getDeviceTemplateDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDeviceTemplateDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatedetails

Retrieves detailed information about a specific device template allowing preview before actual changes

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDeviceTemplateDetails?apiKey=********&DEVICETEMPLATEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | Unique identifier of the device template. | long | - | yes |
| IS_CLONE | Flag indicating whether the device template is a cloned one or not | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "template": [
    {
      "isMultiConfigTemplate": false,
      "operations": [
        "Startup",
        "Running",
        "Vlan",
        "Interface",
        "Inventory",
        "Vtp",
        "Flash",
        "Ip route",
        "Ip bgp summary",
        "Ip ospf neighbor"
      ],
      "DESCRIPTION": "",
      "displayName": "Cisco Catalyst Switch",
      "OSTYPE": "[NA]",
      "TEMPLATENAME": "Cisco_Catalyst_Switch",
      "DEVICETEMPLATEID": 906
    }
  ],
  "isMultiConfigTemplate": false,
  "displayName": "Cisco Catalyst Switch",
  "sysOid": [],
  "PERSONALITYNAME": "CiscoSwitch",
  "VENDORNAME": "Cisco",
  "DEVICETEMPLATEID": 906,
  "LOGGING_LEVEL": "notifications,informational,debugging",
  "operations": [
    "Startup",
    "Running",
    "Vlan",
    "Interface",
    "Inventory",
    "Vtp",
    "Flash",
    "Ip route",
    "Ip bgp summary",
    "Ip ospf neighbor"
  ],
  "VENDORID": 1,
  "protocolCombination": [
    {
      "protocol": "SSH/TELNET",
      "devProtId": [1517, 1518],
      "protocolIds": "ssh_telnet"
    }
  ],
  "BASETEMPLATEID": 21,
  "personality": [
    {
      "PERSONALITYNAME": "CiscoSwitch",
      "PERSONALITYID": 1
    }
  ],
  "vendor": [
    {
      "VENDORID": 1,
... (截斷，完整共 147 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getsnmptrapsettings"></a>
## Get SNMP Trap Settings

- **Endpoint**: `snmpTrapSettingsPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/snmpTrapSettingsPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmptrapsettings

Pre-renders the SNMP Trap settings, allowing a preview of current configuration before updating

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/snmpTrapSettingsPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
  "TRAP_COMMUNITY": "not_to_display",
  "TRAP_MGR_PORT": "162",
  "TRAP_MGR_HOST": "",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcustomcolumn"></a>
## Get Custom Column

- **Endpoint**: `getCustColumns`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getCustColumns`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcustomcolumn

Retrieves all user-defined custom column configurations.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getCustColumns?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "COLUMN_NAME1": "Location",
  "COLUMN_NAME2": "Customer",
  "COLUMN_NAME3": "Group",
  "COLUMN_VALUE1": "TamilNadu",
  "COLUMN_VALUE2": "xyz",
  "COLUMN_VALUE3": "Group A"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getncmdifflimit"></a>
## Get NCM Diff Limit

- **Endpoint**: `getNCMDiffLimit`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getNCMDiffLimit`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getncmdifflimit

Fetches the current diff content limit configuration for NCM.Get Diff Content Limit

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getNCMDiffLimit?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "NCM_DIFF_LIMIT": "5000"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletedevicetemplate"></a>
## Delete Device Template

- **Endpoint**: `deleteDeviceTemplate`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/deleteDeviceTemplate`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletedevicetemplate

Deletes a specific device template

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/deleteDeviceTemplate?apiKey=********&DEVICETEMPLATEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | Unique ID of the device template to delete. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Device template Transition Networks Switch is deleted successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getsshsettings"></a>
## Get SSH Settings

- **Endpoint**: `getSSHSettings`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getSSHSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsshsettings

Fetches SSH configuration details like supported ciphers, key exchange, and hmacs

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getSSHSettings?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
  "ncm.ssh.blockCipherSuites": [],
  "supportedCipherSuits": [
    "aes256-gcm@openssh.com",
    "aes128-gcm@openssh.com",
    "chacha20-poly1305@openssh.com",
    "aes256-ctr",
    "aes192-ctr",
    "aes128-ctr",
    "arcfour256",
    "aes256-cbc",
    "3des-cbc",
    "3des-ctr",
    "aes192-cbc",
    "aes128-cbc",
    "blowfish-cbc",
    "arcfour128",
    "arcfour"
  ],
  "supportedKeyExchanges": [
    "curve25519-sha256",
    "curve25519-sha256@libssh.org",
    "diffie-hellman-group18-sha512",
    "diffie-hellman-group17-sha512",
    "diffie-hellman-group16-sha512",
    "diffie-hellman-group15-sha512",
    "diffie-hellman-group14-sha256",
    "diffie-hellman-group-exchange-sha256",
    "rsa2048-sha256",
    "ecdh-sha2-nistp521",
    "ecdh-sha2-nistp384",
    "ecdh-sha2-nistp256",
    "rsa1024-sha1",
    "diffie-hellman-group14-sha1",
    "diffie-hellman-group-exchange-sha1",
    "diffie-hellman-group1-sha1"
  ],
  "supportedHMacs": [
    "hmac-sha2-512-etm@openssh.com",
    "hmac-sha2-512-96",
    "hmac-sha2-512",
    "hmac-sha2-256-etm@openssh.com",
    "hmac-sha2-256",
    "hmac-sha2-256-96",
    "hmac-sha1-etm@openssh.com",
    "hmac-sha1",
    "hmac-sha1-96",
    "hmac-md5",
    "hmac-md5-etm@openssh.com",
    "hmac-md5-96"
  ],
  "ncm.ssh.allowKeyExchanges": [],
  "ncm.ssh.blockHmacs": [],
  "SCP_RUNNING": false,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getscpserversettings"></a>
## Get SCP Server Settings

- **Endpoint**: `getSCPDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getSCPDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getscpserversettings

Retrieves current SCP server configuration such as username, bind IP, and status.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getSCPDetails?apiKey=********&serverDetails=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| serverDetails | Indicates whether to fetch detailed SCP server information | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
  "SCP_ADDRESS": "10.5.X.X",
  "scpServerDetail": "allip",
  "SCP_SERVER_STATUS": true,
  "scpDefaultPwdChanged": false,
  "scp_password": "not_to_display",
  "isSCPPWDChangeNeed": false,
  "LOCALHOST": "localhost (10.5.X.X)",
  "scp_username": "deviceexpert",
  "SERVER_ADDR": [
    {
      "name": "All IP (10.5.X.X)",
      "value": "allip",
      "selected": true
    },
    {
      "name": "localhost (10.5.X.X)",
      "value": "localhost"
    }
  ],
  "SCP_RUNNING": false,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editscpserversettings"></a>
## Edit SCP Server Settings

- **Endpoint**: `updateSCPDetails`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateSCPDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editscpserversettings

Updates SCP configuration details like credentials, bind IP and service state

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateSCPDetails?apiKey=********&scp_username=deviceexpert&scp_currentPwd=oldpass123&scp_password=newsecurepass&SCP_BINDTO_IP=allip&SCP_SERVER_IP=10.5.x.x&SCP_START_SERVICE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| scp_username | Username used for SCP authentication. | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/',])+$ | No |
| scp_currentPwd | Current password to validate before updating. | String | - | No |
| scp_password | New password to set for SCP access. | String | - | No |
| SCP_BINDTO_IP | IP address to which SCP service binds. | - | ^((allip\|localhost)\|(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))$ | No |
| SCP_SERVER_IP | SCP server IP for connectivity. | - | ^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?).){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$ | No |
| SCP_START_SERVICE | Indicates whether to start or stop the scp service | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Updated Successfully",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editsshsettings"></a>
## Edit SSH Settings

- **Endpoint**: `updateSSHSettings`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/updateSSHSettings`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editsshsettings

Updates SSH configuration such as supported chipers, keyexchanges and hmacs

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/updateSSHSettings?apiKey=********&configurations=%7B%22ncm.ssh.blockCipherSuites%22%3A%22%22%2C%22ncm.ssh.allowKeyExchanges%22%3A%22diffie-hellman-group1-sha1%22%2C%22ncm.ssh.blockHmacs%22%3A%22%22%7D
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| configurations | JSON object specifying new SSH configuration parameters to update. Below are the available keys:<br>1. ncm.ssh.blockCipherSuites<br>2. ncm.ssh.allowKeyExchanges<br>3. ncm.ssh.blockHmacs<br>Sample json:<br>{"ncm.ssh.blockCipherSuites":"aes128-cbc,blowfish-cbc,arcfour128,arcfour","ncm.ssh.allowKeyExchanges":"diffie-hellman-group18-sha512,diffie-hellman-group14-sha1","ncm.ssh.blockHmacs":"hmac-md5,hmac-md5-etm@openssh.com,hmac-md5-96"} | JSONObject | - | yes |

**範例回應** (HTTP 200)

```json
{
  "statusMsg": "Configuration changes updated successfully.",
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getnipperexecutionresult"></a>
## Get Nipper Execution Result

- **Endpoint**: `getNipperDetailedExecResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getNipperDetailedExecResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getnipperexecutionresult

Get Nipper Execution Result

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getNipperDetailedExecResult?apiKey=********&EXECUTION_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Id of the executed schedule nipper report. This can be fetched from getscheduleAudit API response | String | - | No |
| jqgrid_id | jqgrid_id = DENipperDetailedExecList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMNipperBulkExecutionStatus__RESOURCENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMNipperBulkExecutionStatus__RESOURCENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMNipperBulkExecutionStatus__RESOURCENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMNipperBulkExecutionStatus__RESOURCENAME, Column Index: NCMNipperBulkExecutionStatus__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMNipperBulkExecutionStatus__STATUS, Column Index: NCMNipperBulkExecutionStatus__STATUS, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total":110,
  "records":"54749",
  "page":1,
  "rows":
  [
    {
      "id":609,	  "cell":[609,"Test10.5.X.X","SUCCESS","http://10.5.X.X:8888/schedule_results/report/Security_Audit_Report_Nov_20_10_55_00/SecurityAuditReport_For_609_Test10.5.X.X.html","SUCCESS",""]
    },
    {
	"id":7205,
	"cell":[7205,"test123","SUCCESS","http://10.5.X.X:8888/schedule_results/report/Security_Audit_Report_Nov_20_10_55_00/SecurityAuditReport_For_7205_test123.html","SUCCESS",""]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="adddiscovereddevices"></a>
## Add Discovered Devices

- **Endpoint**: `addDiscoveredResources`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/addDiscoveredResources`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddiscovereddevices

Adds devices discovered through discovery reports into the NCM device inventory.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addDiscoveredResources?apiKey=********&REPORTIDS=[101,102]&PROFILEID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTIDS | List of discovery report IDs from which devices should be imported. | JSONArray | - | No |
| PROFILEID | Credential profile ID that needs to associated with the devices added | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "deviceCount": 1,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdiscoverystatus"></a>
## Get Discovery Status

- **Endpoint**: `getDiscoveryStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDiscoveryStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverystatus

Retrieves the discovery status to determine progress or completion for ongoing discovery operations.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDiscoveryStatus?apiKey=********&isServiceNow=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| isServiceNow | Indicates whether to fetch the discovery status for ServiceNow or regular discovery | boolean | - | No |
| jqgrid_id | jqgrid_id = DEDiscoveryStat<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = DiscoveryProfile__PROFILENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = DiscoveryProfile__PROFILENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"DiscoveryProfile__PROFILENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DiscoveryProfile__PROFILENAME, Column Index: DiscoveryProfile__PROFILENAME, Sortable: No, Search: No
- Column Value: DiscoveryRangeDetails__DISCOVERYTYPE, Column Index: DiscoveryRangeDetails__DISCOVERYTYPE, Sortable: No, Search: No
- Column Value: DiscoveryProfile__USERNAME, Column Index: DiscoveryProfile__USERNAME, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "3",
  "page": 1,
  "rows": [
    {
      "cell": [
        3,
        "Profile_2025_11_04_12_09_42",
        "SingleDevice",
        "10.5.X.X",
        1,
        1,
        0,
        1
      ]
    },
    {
      "cell": [
        2,
        "Profile_2025_11_04_12_07_42",
        "SingleDevice",
        "10.5.X.X",
        1,
        1,
        1,
        0
      ]
    },
    {
      "cell": [
        1,
        "Profile_2025_11_03_17_13_16",
        "SingleDevice",
        "10.5.X.X",
        1,
        1,
        1,
        0
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdiscoverydetailedreport"></a>
## Get Discovery Detailed Report

- **Endpoint**: `getDiscoveryDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDiscoveryDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverydetailedreport

Fetches detailed discovery information for a specific discovery profile.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDiscoveryDetails?apiKey=********&profileId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| profileId | Unique ID of the discovery profile whose report details are required | long | - | yes |
| jqgrid_id | jqgrid_id = DEDiscoveryReport<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMDiscoveryReport__IPADDRESS<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMDiscoveryReport__IPADDRESS<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMDiscoveryReport__IPADDRESS","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMDiscoveryReport__IPADDRESS, Column Index: NCMDiscoveryReport__IPADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMDiscoveryReport__SYSOID, Column Index: NCMDiscoveryReport__SYSOID, Sortable: No, Search: Yes
- Column Value: NCMDiscoveryReport__TEMPLATENAME, Column Index: NCMDiscoveryReport__TEMPLATENAME, Sortable: No, Search: Yes
- Column Value: NCMDiscoveryReport__SERIES, Column Index: NCMDiscoveryReport__SERIES, Sortable: No, Search: Yes
- Column Value: NCMDiscoveryReport__MODEL, Column Index: NCMDiscoveryReport__MODEL, Sortable: No, Search: Yes
- Column Value: NCMDiscoveryReport__STATUS, Column Index: NCMDiscoveryReport__STATUS, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "rows": [
    {
      "id": 3,
      "cell": [
        3,
        "10.5.X.X",
        "[NA]",
        "[NA]",
        "[NA]",
        "[NA]",
        "4_FAILURE"
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getresourceidsforipaddresses"></a>
## Get ResourceIds for IPAddresses

- **Endpoint**: `getResourceIdsForIps`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getResourceIdsForIps`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getresourceidsforipaddresses

Retrieves the resource IDs corresponding to the given device IP addresses.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getResourceIdsForIps?apiKey=********&IPADDRESS=[10.5.x.x,10.5.x.x]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| IPADDRESS | List of one or more IP addresses for which the NCM resource IDs are to be fetched. | JSONArray | - | yes |

**範例回應** (HTTP 200)

```json
{
  "resourceIds": [
    609
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdiscoverysummary"></a>
## Get Discovery Summary

- **Endpoint**: `getDiscoverySummary`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDiscoverySummary`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverysummary

Provides a summary of the discovery results

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDiscoverySummary?apiKey=********&profileId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| profileId | Unique ID of the discovery profile for which the summary data is to be fetched | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "profileName": "Profile_2025_11_04_12_07_42",
  "processed": 1,
  "total": 1,
  "success": 1,
  "failure": 0,
  "yetToAdd": 0
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getnoninventorieddevices"></a>
## Get Non Inventoried Devices

- **Endpoint**: `getNCMNonInventoriedDevices`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getNCMNonInventoriedDevices`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getnoninventorieddevices

Retrieves a list of devices detected by NCM that are not yet added to the inventory

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getNCMNonInventoriedDevices?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
[
  {
    "HOSTNAME": "10.5.X.X",
    "CATEGORY": "Unknown",
    "DEVICETYPE": "Unknown",
    "IPADDRESS": "10.5.X.X",
    "ID": "2",
    "MONAME": "10.5.X.X"
  },
  {
    "HOSTNAME": "10.5.X.X",
    "CATEGORY": "Unknown",
    "DEVICETYPE": "Unknown",
    "IPADDRESS": "10.5.X.X",
    "ID": "301",
    "MONAME": "10.5.X.X"
  }
]
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getprobestatus"></a>
## Get Probe Status

- **Endpoint**: `ncmeeGetProbeStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/ncmeeGetProbeStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobestatus

Retrieves the status of a specified probe

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeStatus?apiKey=********&selectedProbe=probe1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| selectedProbe | Probe name to be checked | String | - | yes |

**範例回應** (HTTP 200)

```json
{
  "SERVERSTATUS": true,
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallprobes"></a>
## List All Probes

- **Endpoint**: `ncmeeListProbes`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/ncmeeListProbes`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallprobes

Fetches the list of all probes configured including their names and basic connection details.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/ncmeeListProbes?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"probeList":{"TestProbe":{"displayName":"TestProbe","status":true}}}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getprobeidfordevice"></a>
## Get ProbeId For Device

- **Endpoint**: `ncmeeGetProbeForDevice`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/ncmeeGetProbeForDevice`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobeidfordevice

Retrieves the ID of the probe server associated with a specific device

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeForDevice?apiKey=********&DEVICE_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_ID | Resource ID of the device for which probe ID should be fetched | long | - | yes |

**範例回應** (HTTP 200)

```json
{
  "ProbeName": "10000000001"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getprobedetailsfordevice"></a>
## Get Probe Details for Device

- **Endpoint**: `ncmeeGetProbeDetailsForDevice`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/ncmeeGetProbeDetailsForDevice`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobedetailsfordevice

Retrieves detailed information about the probe server assigned to a specific device

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeDetailsForDevice?apiKey=********&DEVICE_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_ID | Resource ID of the device for which probe details should be fetched | long | - | yes |

**範例回應** (HTTP 200)

```json
{"PROBEID":10000000001,"CUSTOMERID":1,"SERVERSTATUS":true,"PROBENAME":"TestProbe","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpersonalityvendorlist"></a>
## Get Personality Vendor List

- **Endpoint**: `getNewDeviceTemplate`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getNewDeviceTemplate`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getpersonalityvendorlist

Get personality and vendor details for creating new device template

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getNewDeviceTemplate?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "promptActionIds": [
    {
      "PROMPTACTIONID": "yesActionId"
    },
    {
      "PROMPTACTIONID": "TransPortWirelessRouterId"
    },
    {
      "PROMPTACTIONID": "nortelPPActionId"
    },
    {
      "PROMPTACTIONID": "necActionId"
    },
    {
      "PROMPTACTIONID": "netscreenActionId"
    }  ],
  "operations": [
    "Startup",
    "Running",
    "Vlan",
    "Interface",
    "Inventory",
    "Vtp",
    "Flash",
    "Ip route",
    "Ip bgp summary",
    "Ip ospf neighbor"
  ],
  "baseTemplates": [
    {
      "displayName": "MiMOMax-T",
      "id": 1
    },
    {
      "displayName": "MiMOMax-P",
      "id": 2
    },
    {
      "displayName": "BlueCoatProxy SGOS Version 6.x",
      "id": 19
    },
    {
      "displayName": "Cisco IOS Router",
      "id": 20
    },
    {
      "displayName": "Cisco IOS Switch",
      "id": 21
    }
  ],
  "categories": [
    "Load Balancer",
    "Switch",
    "Server",
    "Access Point",
    "Router",
    "General",
    "Controller",
    "Firewall"
... (截斷，完整共 106 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdevicetemplatename"></a>
## Get Device Template Name

- **Endpoint**: `getDeviceTemplateName`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDeviceTemplateName`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatename

Get device template name of the given device template ID, used when viewing the device template for adding snapshot configlets

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDeviceTemplateName?apiKey=********&DEVICETEMPLATEID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICETEMPLATEID | ID of the device template, the value can be obtained from "getDeviceTemplateDetails" api | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"TemplateName":"Cisco IOS Router","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="syncservicenowdevices"></a>
## Sync Service Now Devices

- **Endpoint**: `syncServiceNowDevicesWithNCM`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/syncServiceNowDevicesWithNCM`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#syncservicenowdevices

Sync service now devices with NCM

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/syncServiceNowDevicesWithNCM?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 500 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listallvendors"></a>
## List All Vendors

- **Endpoint**: `vendorMap`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/vendorMap`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallvendors

Lists all the vendors and its display name, it is used to get vendor list in Sysoid Add/Edit page, Add Device page,etc

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/vendorMap?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "vendors": [
        {
            "DisplayName": "HPE (3Com)",
            "Name": "3Com"
        },
       {
            "DisplayName": "XASJ",
            "Name": "XASJ"
        },
        {
            "DisplayName": "Yamaha",
            "Name": "Yamaha"
        },
        {
            "DisplayName": "ZTE",
            "Name": "ZTE"
        },
        {
            "DisplayName": "ZyXEL",
            "Name": "ZyXEL"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="vendorwiseconfiglets"></a>
## Vendorwise Configlets

- **Endpoint**: `getConfiglet`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getConfiglet`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwiseconfiglets

To list all configlets associated to a specific vendor, when executing configlet on a specific device this API is used to show all configlets matching the device vendor

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getConfiglet?apiKey=********&VENDOR_NAME=Fortinet
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VENDOR_NAME | Specify the vendor name, it provides the list of configlets associated with the vendor(Ex: Cisco, Dell) | - | ^([p{L}p{N}s-()])+$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "CONFIGLET": {
        "9": "Fortigate_Firewall_V4_Enable_Change_detection",
        "71": "Fortigate_SendSyslogs"
    }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="vendorwisedevices"></a>
## Vendorwise Devices

- **Endpoint**: `getDevicesforVendor`
- **Method**: `GET`
- **Path**: `/api/json/ncmsettings/getDevicesforVendor`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwisedevices

To list devices belonging to a specific vendor, it can be used in selecting devices for Device Group, Schedule, Credential Rule, Configlet, like wherever NCM has requirement to select devices for an operation.

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/getDevicesforVendor?apiKey=********&VENDOR_NAME=Fortinet
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| VENDOR_NAME | Specify the vendor name, it provides the list of devices belonging to the vendor(Ex: Cisco, Dell) | - | ^([p{L}p{N}s-()])+$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "vendorHostMap": [
        {
            "hostName": "10.5.X.X",
            "id": 1
        },
        {
            "hostName": "10.5.X.X",
            "id": 301
        },
        {
            "hostName": "10.5.X.X",
            "id": 305
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="adddevice"></a>
## Add Device

- **Endpoint**: `addDevice`
- **Method**: `POST`
- **Path**: `/api/json/ncmsettings/addDevice`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddevice

This API is used to add non-snmp devices which cannot be or not discovered automatically to the NCM manually.
We can add
- devices one by one with IPADDRESS param
- multiple devices with BULKIPADDRESSES param
- devices failed to get discovered using DISCOVERY_PROFILE_ID & ARE_FAILED_DISCOVERY_DEVICES param

**範例 URL**

```
http://localhost:8060/api/json/ncmsettings/addDevice?apiKey=********&IPADDRESS=10.5.x.x&DEVICE_BEHAVIOUR=Cisco IOS Switch&VENDOR_NAME=Cisco&SERIES=2900&MODEL=WS-C2960X-48TS-L&ISMANUALADDITION=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_BEHAVIOUR | Name the device template to which the device needs to be associated | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | No |
| ISMANUALADDITION | Set as true if device is added manually by the user. Set as false if it is the done by NCM automatically. | boolean | - | No |
| SERIES | Series of the device that is to be added | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | No |
| MODEL | Model of the device that is to be added | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_+\/',[]()])+$ | No |
| COLUMNNAME1 | Value of custom column if any | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| COLUMNNAME2 | Value of custom column if any | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| COLUMNNAME3 | Value of custom column if any | - | ^([p{L}p{N}P{InBasicLatin}.!:@#$s-_\/'[],])+$ | No |
| BULKIPADDRESSES | Array of ipaddresses that needs to be added in case you wish to add the multiple devices at once. | JSONArray | - | No |
| IPADDRESS | IPAddress of the single device that needs to added. | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | No |
| VENDOR_NAME | Name of the vendor to which the device belongs | - | ^([p{L}p{N}+_s()-])+$ | No |
| DISCOVERY_PROFILE_ID | Profile Id of the Discovery profile whose failed devices needs to added | long | - | No |
| ARE_FAILED_DISCOVERY_DEVICES | Set as true to add the set of devices that failed to get discovered using snmp. DISCOVERY_PROFILE_ID is mandatory to use this param | boolean | - | No |
| TAG_ID | ID of the tag to which the device needs to categorized | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "resourceId": 607,
  "credRuleUpdate": true,
  "statusMsg": "Success",
  "Message": "Device has been added successfully. Specify credentials now.",
  "ipAddress": "10.5.X.X",
  "bulkResourceIds": [
    607
  ],
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
