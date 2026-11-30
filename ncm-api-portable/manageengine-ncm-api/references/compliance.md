# NCM REST API — Compliance

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html （89 個 API）

## 目錄

- [Run Compliance Check](#runcompliancecheck) — `POST /api/json/v2/ncmcompliance/exeComplianceCheck`
- [Get List of Compliance Rules](#getlistofcompliancerules) — `GET /api/json/ncmcompliance/getCmpRules`
- [Get All Compliance Rules V2](#getallcompliancerulesv2) — `GET /api/json/v2/ncmcompliance/getCmpRules`
- [Get All of Compliance Rule Groups](#getallofcompliancerulegroups) — `GET /api/json/ncmcompliance/getComplianceGroups`
- [Get All Compliance Rule Groups V2](#getallcompliancerulegroupsv2) — `GET /api/json/v2/ncmcompliance/getComplianceGroups`
- [Get Compliance Tree JSON Data](#getcompliancetreejsondata) — `GET /api/json/ncmcompliance/getCompTreeData`
- [Get Policy Group Metadata](#getpolicygroupmetadata) — `GET /api/json/ncmcompliance/getPolicyGroupMetaData`
- [Get Policy Metadata](#getpolicymetadata) — `GET /api/json/ncmcompliance/getPolicyMetaData`
- [Get Rule Group Metadata](#getrulegroupmetadata) — `GET /api/json/ncmcompliance/getRuleGroupMetaData`
- [Get Rule Metadata](#getrulemetadata) — `GET /api/json/ncmcompliance/getRuleMetaData`
- [Get All Command Template Names](#getallcommandtemplatenames) — `GET /api/json/ncmcompliance/getCommandTemplates`
- [Get All Global Variables](#getallglobalvariables) — `GET /api/json/ncmcompliance/getGlobalVariables`
- [Get Adhoc Result For Rules](#getadhocresultforrules) — `GET /api/json/ncmcompliance/getAdhocRulesList`
- [Get All Compliance Policy Names](#getallcompliancepolicynames) — `GET /api/json/ncmcompliance/getAllPolicyNames`
- [Get Complete Rule Result Details](#getcompleteruleresultdetails) — `GET /api/json/ncmcompliance/getRuleResult`
- [Get Command Execution Output](#getcommandexecutionoutput) — `GET /api/json/ncmcompliance/getRuleCommandOutputResult`
- [Get Command Template Details](#getcommandtemplatedetails) — `GET /api/json/ncmcompliance/getCommandTemplateDetails`
- [Get Compliance Details](#getcompliancedetails) — `GET /api/json/ncmcompliance/getComplianceDetails`
- [Get Policy Compliance Metadata V2](#getpolicycompliancemetadatav2) — `GET /api/json/v2/ncmcompliance/getComplianceDetails`
- [Get Policies of a Policy Standard](#getpoliciesofapolicystandard) — `GET /api/json/ncmcompliance/getCompliancePoliciesList`
- [Get Policy Column Model](#getpolicycolumnmodel) — `GET /api/json/ncmcompliance/getColModelForPolicy`
- [Get Policy Result Data](#getpolicyresultdata) — `GET /api/json/ncmcompliance/getCompliancePolicyResult`
- [Get Rule Group Column Model](#getrulegroupcolumnmodel) — `GET /api/json/ncmcompliance/getColModelForRuleGroup`
- [Get Rule Group Result Data](#getrulegroupresultdata) — `GET /api/json/ncmcompliance/getComplianceRuleGroupResult`
- [Get Compliance Rule Result](#getcomplianceruleresult) — `GET /api/json/ncmcompliance/getComplianceRuleResult`
- [Mark or Unmark a Policy as Favourite](#markorunmarkapolicyasfavourite) — `POST /api/json/ncmcompliance/addRemovePolicyAsFavourite`
- [Get Rule Compliance Details](#getrulecompliancedetails) — `GET /api/json/ncmcompliance/getRuleCompliances`
- [Get Rule Compliance Details V2](#getrulecompliancedetailsv2) — `GET /api/json/v2/ncmcompliance/getRuleCompliances`
- [Export a Policy as XML](#exportapolicyasxml) — `POST /api/json/ncmcompliance/exportPolicy`
- [Export Rule Groups as XML](#exportrulegroupsasxml) — `POST /api/json/ncmcompliance/exportRuleGroup`
- [Export Rules as XML](#exportrulesasxml) — `POST /api/json/ncmcompliance/exportRule`
- [Update Rule Compliance Status](#updaterulecompliancestatus) — `POST /api/json/ncmcompliance/updateRuleComplianceStatus`
- [Enable a Policy or Rule Group or Rule](#enableapolicyorrulegrouporrule) — `POST /api/json/ncmcompliance/enableDisableComplianceEntity`
- [Disable a Policy or Rule Group or Rule](#disableapolicyorrulegrouporrule) — `POST /api/json/ncmcompliance/enableDisableComplianceEntity`
- [Get Compliance Popup Table](#getcompliancepopuptable) — `GET /api/json/v2/ncmcompliance/getCompliancePopupTable`
- [Get Rule Prerender Data](#getruleprerenderdata) — `GET /api/json/v2/ncmcompliance/getRulePreRenders`
- [Get Rule Group Associations](#getrulegroupassociations) — `GET /api/json/ncmcompliance/getRuleGroupAssociation`
- [Get Rule Associations](#getruleassociations) — `GET /api/json/ncmcompliance/getRuleAssociation`
- [Update Rule Group Associations](#updaterulegroupassociations) — `POST /api/json/ncmcompliance/ruleGroupAssociation`
- [Update Rule Associations](#updateruleassociations) — `POST /api/json/ncmcompliance/ruleAssociation`
- [Get Unassociated Policies List](#getunassociatedpolicieslist) — `GET /api/json/v2/ncmcompliance/getComplianceList`
- [Get List of Compliance Rule Groups v1](#getlistofcompliancerulegroupsv1) — `GET /api/json/ncmcompliance/getComplianceGroups`
- [Get Compliance Details v1](#getcompliancedetailsv1) — `GET /api/json/ncmcompliance/getComplianceDetails`
- [Get Rule Compliance Details v1](#getrulecompliancedetailsv1) — `GET /api/json/ncmcompliance/getRuleCompliances`
- [Associate Policies](#associatepolicies) — `POST /api/json/v2/ncmcompliance/exeAssociatePolicies`
- [Associate Policies and Run Compliance Check](#associatepoliciesandruncompliancecheck) — `POST /api/json/v2/ncmcompliance/exeAssociatePolicies`
- [Add Rule Group Prerender Data](#addrulegroupprerenderdata) — `GET /api/json/v2/ncmcompliance/getRuleGroupPreRenders`
- [Edit Rule Group Prerender Data](#editrulegroupprerenderdata) — `GET /api/json/v2/ncmcompliance/getRuleGroupPreRenders`
- [Edit Policy Prerender Data](#editpolicyprerenderdata) — `GET /api/json/v2/ncmcompliance/getPolicyPreRenders`
- [Add Policy Prerender Details](#addpolicyprerenderdetails) — `GET /api/json/v2/ncmcompliance/getPolicyPreRenders`
- [Get Resource Policy Information](#getresourcepolicyinformation) — `GET /api/json/ncmcompliance/getResPolicyInfo`
- [Get Central Policies List](#getcentralpolicieslist) — `GET /api/json/ncmcompliance/getCentralComplianceList`
- [Get Compliance Policy Violations](#getcompliancepolicyviolations) — `GET /api/json/ncmcompliance/getCompliancePolicyViolations`
- [Get FV Grid Severity Count](#getfvgridseveritycount) — `GET /api/json/ncmcompliance/getFirmwareVulnerabilityGridSeverityCount`
- [Get FV Details](#getfvdetails) — `GET /api/json/ncmcompliance/getFirmVulnDetails`
- [Get NCM FV List All Sub Grid](#getncmfvlistallsubgrid) — `GET /api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid`
- [Get FV Last Update Details](#getfvlastupdatedetails) — `GET /api/json/ncmcompliance/getFVLastUpdatedDetails`
- [Save FV Cve State Values](#savefvcvestatevalues) — `POST /api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues`
- [Get Cve Details For FV Cve Search Tool](#getcvedetailsforfvcvesearchtool) — `GET /api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool`
- [Stop Cve Search Tool](#stopcvesearchtool) — `GET /api/json/ncmcompliance/stopCveSearchTool`
- [Get Cve Grid Details For Search](#getcvegriddetailsforsearch) — `GET /api/json/ncmcompliance/getCveGridDetailsForSearchTool`
- [Get FV Dashboard Table](#getfvdashboardtable) — `GET /api/json/ncmcompliance/getFirmwareVulnerabilityDashBoardTable`
- [Get FV Grid](#getfvgrid) — `GET /api/json/ncmcompliance/getFirmVulnGrid`
- [Get Snap Shot FV Details](#getsnapshotfvdetails) — `GET /api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails`
- [Get Cve Details For FV](#getcvedetailsforfv) — `GET /api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability`
- [Get Cve Affected Device Details](#getcveaffecteddevicedetails) — `GET /api/json/ncmcompliance/getCveAffectedDeviceDetails`
- [Start FV Sync Process](#startfvsyncprocess) — `POST /api/json/ncmcompliance/startFirmwareVulDataSyncProcess`
- [Set FV Periodic Update Time](#setfvperiodicupdatetime) — `POST /api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime`
- [Save Comment Val Cve Details](#savecommentvalcvedetails) — `POST /api/json/ncmcompliance/saveCommentValCveDetails`
- [Get FV Device Report Table](#getfvdevicereporttable) — `GET /api/json/ncmcompliance/getFirmVulDeviceReportTable`
- [Get FV Version Dash Table](#getfvversiondashtable) — `GET /api/json/ncmcompliance/getFirmVulVersionDashTable`
- [Get FV Cve Severity Status](#getfvcveseveritystatus) — `GET /api/json/ncmcompliance/getFirmVulCveSeverityStatus`
- [Get FV Device Severity Status](#getfvdeviceseveritystatus) — `GET /api/json/ncmcompliance/getFirmVulDeviceSeverityStatus`
- [Get FV Version Severity Status](#getfvversionseveritystatus) — `GET /api/json/ncmcompliance/getFirmVulVersionSeverityStatus`
- [Get FV Dash Data Count](#getfvdashdatacount) — `GET /api/json/ncmcompliance/getFirmVulDashDataCount`
- [Get FV HV Device Dash Table](#getfvhvdevicedashtable) — `GET /api/json/ncmcompliance/getFirmVulHighVulDeviceDashTable`
- [Get FV Discover Dash Wid Get Count](#getfvdiscoverdashwidgetcount) — `GET /api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount`
- [Request FV Data Update](#requestfvdataupdate) — `POST /api/json/ncmcompliance/requestFirmVulDataUpdate`
- [Get FV Exposed Devices List](#getfvexposeddeviceslist) — `GET /api/json/ncmcompliance/getFirmVulnExposedDevicesList`
- [Get FV Exposed Device Vul](#getfvexposeddevicevul) — `GET /api/json/ncmcompliance/getFirmVulExposedDeviceVul`
- [Get FV Version Sub Table](#getfvversionsubtable) — `GET /api/json/ncmcompliance/getFirmVulVersionSubTable`
- [Get FV Exposed Device Dash Count](#getfvexposeddevicedashcount) — `GET /api/json/ncmcompliance/getFirmVulnExposedDeviceDashCount`
- [Get FV Version Dist Dash Count](#getfvversiondistdashcount) — `GET /api/json/ncmcompliance/getFirmVulnVersionDistDashCount`
- [Get FV Device With Patches Count](#getfvdevicewithpatchescount) — `GET /api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount`
- [Get FV Patches List](#getfvpatcheslist) — `GET /api/json/ncmcompliance/getFirmVulnPatchesList`
- [Get FV Device Patches](#getfvdevicepatches) — `GET /api/json/ncmcompliance/getFirmVulnDevicePatches`
- [Get Patch Tree Details](#getpatchtreedetails) — `GET /api/json/ncmcompliance/getPatchTreeDetails`
- [Get FV Latest Patch Details](#getfvlatestpatchdetails) — `GET /api/json/ncmcompliance/getVulnLatestPatchDetails`
- [Get FV Patch Cve Details](#getfvpatchcvedetails) — `GET /api/json/ncmcompliance/getVulnPatchCveDetails`

<a id="runcompliancecheck"></a>
## Run Compliance Check

- **Endpoint**: `exeComplianceCheck`
- **Method**: `POST`
- **Path**: `/api/json/v2/ncmcompliance/exeComplianceCheck`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#runcompliancecheck

Executes compliance check for the given policy id, rule group id, rule id, resource id and device group id

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/exeComplianceCheck?apiKey=********&COMPRULE_ID=[101,102]&COMPPOLICY_IDS=[201]&COMP_RULE_GROUP_IDS=[301]&RESOURCEID=[305,309]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| COMPRULE_ID | Unique identifier of the rules | JSONArray | - | No |
| COMPPOLICY_IDS | Unique identifier of the policies | JSONArray | - | No |
| COMP_RULE_GROUP_IDS | Unique identifier of the rule groups | JSONArray | - | No |
| RESOURCEID | Unique identifier of the devices | JSONArray | - | No |
| DEVICE_GROUP_ID | Unique identifier of the device group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Compliance Check operation is in progress. Refresh the page after sometime",
    "isEmpty": false,
    "isPartial": false,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getlistofcompliancerules"></a>
## Get List of Compliance Rules

- **Endpoint**: `getCmpRules`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCmpRules`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getlistofcompliancerules

Returns complete list of compliance rules

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCmpRules?apiKey=********&hideStandard=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEAddGroupRulesList,DEAllRulesList,DEComplianceRulesList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMComplianceRule__COMPRULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMComplianceRule__COMPRULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMComplianceRule__COMPRULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMComplianceRule__COMPRULE_NAME, Column Index: NCMComplianceRule__COMPRULE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__DESCRIPTION, Column Index: NCMComplianceRule__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__VIOLATION_SEVERITY, Column Index: NCMComplianceRule__VIOLATION_SEVERITY, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__REMEDIATION_DESCR, Column Index: NCMComplianceRule__REMEDIATION_DESCR, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__CREATED_BY, Column Index: NCMComplianceRule__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__LAST_MODIFIED_BY, Column Index: NCMComplianceRule__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__CRITERIA_TYPE, Column Index: NCMComplianceRule__CRITERIA_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMTemplate__TEMPLATE_NAME, Column Index: NCMTemplate__TEMPLATE_NAME, Sortable: Yes, Search: Yes
- Column Value: ASSOCIATE, Column Index: ASSOCIATE, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 902,
            "cell": [
                902,
                ".clone",
                "test description",
                null,
                null,
                "admin",
                "admin",
                "[NA]",
                "FLOW",
                "[NA]",
                "[NA]",
                ".clone"
            ]
        },
        {
            "id": 904,
            "cell": [
                904,
                "Test compliance rule",
                "[NA]",
                null,
                null,
                "admin",
                "admin",
                "[NA]",
                "FLOW",
                "[NA]",
                "[NA]",
                "Test compliance rule"
            ]
        },
        {
            "id": 901,
            "cell": [
                901,
                "Test rule",
                "test description",
                null,
                null,
                "admin",
                "admin",
                "[NA]",
                "FLOW",
                "[NA]",
                "[NA]",
                "Test rule"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallcompliancerulesv2"></a>
## Get All Compliance Rules V2

- **Endpoint**: `getCmpRules`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getCmpRules`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancerulesv2

Returns a list of all compliance rules based on the provided filter

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getCmpRules?apiKey=********&filter=STANDARD
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| filter | Used to filter rules | - | ^(CUSTOM\|STANDARD)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = ComplianceAllRulesV2List<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMComplianceRule__COMPRULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMComplianceRule__COMPRULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMComplianceRule__COMPRULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: COMPRULE_NAME, Column Index: NCMComplianceRule__COMPRULE_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMComplianceRule__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: CRITERIA_TYPE, Column Index: NCMComplianceRule__CRITERIA_TYPE, Sortable: No, Search: No
- Column Value: CREATED_BY, Column Index: NCMComplianceRule__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_BY, Column Index: NCMComplianceRule__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes
- Column Value: IS_STANDARD, Column Index: NCMComplianceRule__IS_STANDARD, Sortable: Yes, Search: No
- Column Value: TAGNAME, Column Index: NCMTag__DISPLAYNAME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "CRITERIA_TYPE": "FLOW",
            "DESCRIPTION": "Test description",
            "TAGNAME": "[NA]",
            "id": 601,
            "isDisabled": false,
            "IS_STANDARD": true,
            "isRestricted": false,
            "COMPRULE_NAME": "Test Rule"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallofcompliancerulegroups"></a>
## Get All of Compliance Rule Groups

- **Endpoint**: `getComplianceGroups`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceGroups`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallofcompliancerulegroups

Returns complete list of compliance groups

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceGroups?apiKey=********&hideStandard=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEAllGroupsList,DEAddPolicyGroupsList,DEcomplianceRGroupsList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCompRuleGroup__COMPRULEGROUP_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCompRuleGroup__COMPRULEGROUP_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCompRuleGroup__COMPRULEGROUP_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMCompRuleGroup__COMPRULEGROUP_NAME, Column Index: NCMCompRuleGroup__COMPRULEGROUP_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMCompRuleGroup__DESCRIPTION, Column Index: NCMCompRuleGroup__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMCompRuleGroup__CREATED_BY, Column Index: NCMCompRuleGroup__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMCompRuleGroup__LAST_MODIFIED_BY, Column Index: NCMCompRuleGroup__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 303,
            "cell": [
                303,
                "Test RG 2",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 305,
            "cell": [
                305,
                "Test Rule group",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "Test rule group",
                "test description",
                "admin",
                "admin",
                "[NA]"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallcompliancerulegroupsv2"></a>
## Get All Compliance Rule Groups V2

- **Endpoint**: `getComplianceGroups`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getComplianceGroups`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancerulegroupsv2

Returns a list of all compliance rule groups based on the provided filter

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getComplianceGroups?apiKey=********&filter=STANDARD
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| filter | Used to filter rule groups | - | ^(CUSTOM\|STANDARD)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = ComplianceAllRuleGroupsV2List<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCompRuleGroup__COMPRULEGROUP_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCompRuleGroup__COMPRULEGROUP_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCompRuleGroup__COMPRULEGROUP_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: COMPRULEGROUP_NAME, Column Index: NCMCompRuleGroup__COMPRULEGROUP_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMCompRuleGroup__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: CREATED_BY, Column Index: NCMCompRuleGroup__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_BY, Column Index: NCMCompRuleGroup__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "CREATED_BY": "admin",
            "COMPRULEGROUP_NAME": "Test rule group",
            "LAST_MODIFIED_BY": "admin",
            "DESCRIPTION": "test description",
            "TAGNAME": "[NA]",
            "id": 301,
            "isDisabled": false,
            "isRestricted": false
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancetreejsondata"></a>
## Get Compliance Tree JSON Data

- **Endpoint**: `getCompTreeData`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCompTreeData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancetreejsondata

Returns complete JSONObject of compliance policy tree data for every policy standards along with favourites, custom and all policies

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCompTreeData?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": [
        {
            "data": {
                "isCompCheckDone": false,
                "isStandard": false,
                "isCompCheckInProgress": false,
                "isDeviceAssociated": false,
                "isDisabled": false,
                "complianceState": "COMP_CHECK_NOT_DONE",
                "isFavourite": true,
                "isRestricted": false
            },
            "id": "policyGroup_FAVOURITE",
            "text": "Favourites (0)"
        },
        {
            "data": {
                "isCompCheckDone": false,
                "isStandard": false,
                "isCompCheckInProgress": false,
                "isDeviceAssociated": false,
                "isDisabled": false,
                "complianceState": "COMP_CHECK_NOT_DONE",
                "isFavourite": false,
                "isRestricted": false
            },
            "children": [
                {
                    "data": {
                        "isCompCheckDone": false,
                        "isStandard": false,
                        "isCompCheckInProgress": false,
                        "isDeviceAssociated": false,
                        "isDisabled": false,
                        "complianceState": "COMP_CHECK_NOT_DONE",
                        "isFavourite": false,
                        "isRestricted": false
                    },
                    "children": [
                        {
                            "data": {
                                "isCompCheckDone": false,
                                "isStandard": false,
                                "isCompCheckInProgress": false,
                                "isDeviceAssociated": false,
                                "isDisabled": false,
                                "complianceState": "COMP_CHECK_NOT_DONE",
                                "isFavourite": false,
                                "isRestricted": false
                            },
                            "id": "policyGroup_ALL_policy_301_rule_901",
                            "text": "Test rule"
                        }
                    ],
                    "id": "policyGroup_ALL_policy_301",
                    "text": "Test policy (1)"
                }
            ],
            "id": "policyGroup_ALL",
... (截斷，完整共 168 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpolicygroupmetadata"></a>
## Get Policy Group Metadata

- **Endpoint**: `getPolicyGroupMetaData`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getPolicyGroupMetaData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicygroupmetadata

Returns policy group metadata which includes violation count and percentage of policies, devices, critical policies and critical devices

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getPolicyGroupMetaData?apiKey=********&POLICY_STANDARD=CUSTOM
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_STANDARD | Indicates the policy standard | - | ^(ALL\|FAVOURITE\|CUSTOM\|CIS\|STIG\|HIPAA\|SOX)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "noOfPoliciesViolated": 1,
    "noOfCriticalPoliciesViolatedPercent": 100,
    "noOfCriticalDevicesViolatedPercent": 100,
    "noOfCriticalPoliciesViolated": 1,
    "noOfDevicesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "noOfCriticalDevicesViolated": 1,
    "message": "Policy group meta data successfully retrieved",
    "noOfPoliciesViolatedPercent": 100,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpolicymetadata"></a>
## Get Policy Metadata

- **Endpoint**: `getPolicyMetaData`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getPolicyMetaData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicymetadata

Returns policy metadata which includes violation count and percentage of rules, devices, critical rules and critical devices

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getPolicyMetaData?apiKey=********&POLICY_ID=102
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "noOfCriticalRulesViolatedPercent": 100,
    "noOfCriticalDevicesViolatedPercent": 100,
    "noOfDevicesViolated": 1,
    "noOfRulesViolatedPercent": 100,
    "noOfRulesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "noOfCriticalDevicesViolated": 1,
    "message": "Policy meta data successfully retrieved",
    "noOfCriticalRulesViolated": 1,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulegroupmetadata"></a>
## Get Rule Group Metadata

- **Endpoint**: `getRuleGroupMetaData`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleGroupMetaData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupmetadata

Returns rule group metadata which includes violation count and percentage of rules, devices, critical rules and critical devices

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleGroupMetaData?apiKey=********&POLICY_ID=102&RULE_GROUP_ID=105
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "noOfCriticalRulesViolatedPercent": 100,
    "noOfCriticalDevicesViolatedPercent": 100,
    "noOfDevicesViolated": 1,
    "noOfRulesViolatedPercent": 100,
    "noOfRulesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "noOfCriticalDevicesViolated": 1,
    "message": "Rule group meta data successfully retrieved",
    "noOfCriticalRulesViolated": 1,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulemetadata"></a>
## Get Rule Metadata

- **Endpoint**: `getRuleMetaData`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleMetaData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulemetadata

Returns rule metadata which includes compliant, violation count and percentage of devices and successful, pending count and percentage of remediations

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleMetaData?apiKey=********&POLICY_ID=201&RULE_GROUP_ID=301&RULE_ID=601
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| RULE_ID | Unique identifier of the rule | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "noOfDevicesCompliant": 0,
    "noOfPendingRemediation": 0,
    "noOfDevicesCompliantPercent": 0,
    "noOfDevicesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "message": "Rule meta data successfully retrieved",
    "noOfSuccessfulRemediationPercent": 0,
    "noOfPendingRemediationPercent": 0,
    "noOfSuccessfulRemediation": 0,
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallcommandtemplatenames"></a>
## Get All Command Template Names

- **Endpoint**: `getCommandTemplates`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCommandTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcommandtemplatenames

Returns a list of all command templates

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCommandTemplates?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = CommandTemplateList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCommandTemplates__TEMPLATE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCommandTemplates__TEMPLATE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCommandTemplates__TEMPLATE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: TEMPLATE_NAME, Column Index: NCMCommandTemplates__TEMPLATE_NAME, Sortable: No, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMCommandTemplates__DESCRIPTION, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "TEMPLATE_NAME": "Test command template",
            "DESCRIPTION": "test description",
            "id": 301
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallglobalvariables"></a>
## Get All Global Variables

- **Endpoint**: `getGlobalVariables`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getGlobalVariables`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallglobalvariables

Returns a list of all global variables

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getGlobalVariables?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "globalVariables": [
    {
      "variableType": "USER_INPUT",
      "displayName": "",
      "name": "$globalVariable",
      "isGlobal": true,
      "description": "",
      "id": 1763532658567579,
      "value": "S+",
      "isUsed": true
    }
  ],
  "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getadhocresultforrules"></a>
## Get Adhoc Result For Rules

- **Endpoint**: `getAdhocRulesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getAdhocRulesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getadhocresultforrules

Returns list of rules along with compliance status that are retrieved from ad hoc test against the selected resource

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getAdhocRulesList?apiKey=********&resultId=101&resourceId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Unique identifier of the device | long | - | No |
| resultId | Unique identifier of policy, rule, resource and their corresponding result mapping | - | ^d+_[0-9]{1,4}$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = ComplianceAdhocRuleResult<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMComplianceRule__COMPRULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMComplianceRule__COMPRULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMComplianceRule__COMPRULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: COMPRULE_NAME, Column Index: NCMComplianceRule__COMPRULE_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMComplianceRule__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "STATUS": "VIOLATION",
            "DESCRIPTION": "test description",
            "id": 901,
            "COMPRULE_NAME": "Test rule"
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getallcompliancepolicynames"></a>
## Get All Compliance Policy Names

- **Endpoint**: `getAllPolicyNames`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getAllPolicyNames`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancepolicynames

Returns a list of all available policies

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getAllPolicyNames?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"policies":[{"name":"Test policy","id":301}],"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompleteruleresultdetails"></a>
## Get Complete Rule Result Details

- **Endpoint**: `getRuleResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompleteruleresultdetails

Return the rule result object for every validation items configured for the rule

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleResult?apiKey=********&ruleId=601&resultId=1001&complianceResult=Violation
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| policyId | Unique identifier of the policy | long | - | No |
| resPolicyId | Unique identifier of the resource and policy mapping | long | - | No |
| ruleId | Unique identifier of the rule | long | - | yes |
| resourceId | Unique identifier of the device | long | - | No |
| itemId | Unique identifier of the rule item | long | - | No |
| pageNo | Grid page number | int | - | No |
| viewsPerPage | Views per page present in grid. Lists only selected number of data per page. | int | - | No |
| uniqueId | Identifies each children of an item result like each block result of block match item | - | ^d+_[0-9]{1,4}$ | No |
| resultId | Unique identifier of policy, rule, resource and their corresponding result mapping | - | ^d+_[0-9]{1,4}$ | No |
| complianceResult | Used to filter result data based on compliance status | - | (All\|Violation\|Compliant) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "result": [
    {
      "variableValues": {
        "globalVariable": "S+"
      },
      "result": {
        "conditionsResult": [
          {
            "result": false,
            "criteria": {
              "condition": "SHOULD_CONTAIN",
              "pattern": "test pattern S+",
              "count": -1,
              "id": "1",
              "operator": "false"
            },
            "matcherInfos": []
          }
        ],
        "finalResult": false
      },
      "itemId": 1763531855124848,
      "itemDetails": {
        "trueLink": 1763531865276536,
        "scope": {
          "details": {
            "commandTemplatedId": 301,
            "selectedField": "",
            "selectedVariable": ""
          },
          "type": "COMMAND_OUTPUT"
        },
        "falseLink": 1763531867052379,
        "id": 1763531855124848,
        "operation": {
          "details": {
            "criteria": {
              "criteriaList": [
                {
                  "condition": "SHOULD_CONTAIN",
                  "pattern": "test pattern $globalVariable",
                  "count": -1,
                  "id": "1",
                  "operator": "false"
                }
              ],
              "criteriaExpression": ""
            },
            "name": "Test"
          },
          "type": "CONDITION"
        }
      },
      "type": "CONDITION"
    },
    {
      "itemId": 1763531867052379,
      "remediationProcedure": "",
      "remediationConfiglet": -1,
... (截斷，完整共 95 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcommandexecutionoutput"></a>
## Get Command Execution Output

- **Endpoint**: `getRuleCommandOutputResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleCommandOutputResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandexecutionoutput

Returns the command template execution for the selected rule's selected item's selected result item for the selected device

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleCommandOutputResult?apiKey=********&ruleId=601&itemId=1763531855124848&resourceId=8&resultId=91200580768400_4493
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ruleId | Unique identifier of the rule | long | - | yes |
| itemId | Unique identifier of the rule item | long | - | No |
| resourceId | Unique identifier of the device | long | - | No |
| uniqueId | Identifies each children of an item result like each block result of block match item | - | ^d+_[0-9]{1,4}$ | No |
| resultId | Unique identifier of policy, rule, resource and their corresponding result mapping | - | ^d+_[0-9]{1,4}$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "commandOutput": "n-bash: test: response: unary operator expectednroot@abc-ef12-1:~# ",
    "templateName": "Test command template",
    "isDistributed": false,
    "templateDesc": "test description",
    "commandsList": [
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_0_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_0_90054919353100",
            "executionGroupId": 2401,
            "promptActionId": "NA",
            "id": 0,
            "sequenceId": 0,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test paging command",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        },
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_1_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_1_90054919353100",
            "executionGroupId": 2401,
            "responseSelection": true,
            "promptActionId": "NA",
            "id": 1,
            "sequenceId": 1,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test response command",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcommandtemplatedetails"></a>
## Get Command Template Details

- **Endpoint**: `getCommandTemplateDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCommandTemplateDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandtemplatedetails

Returns complete data of the command template

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCommandTemplateDetails?apiKey=********&templateId=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| templateId | Unique identifier of the command template | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "msg": "Command Template Details Retrieved Successfully",
    "templateName": "Test command template",
    "isDistributed": false,
    "templateDesc": "test description",
    "commandsList": [
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_0_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_0_90054919353100",
            "executionGroupId": 2401,
            "promptActionId": "NA",
            "id": 0,
            "sequenceId": 0,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test paging command",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        },
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_1_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_1_90054919353100",
            "executionGroupId": 2401,
            "responseSelection": true,
            "promptActionId": "NA",
            "id": 1,
            "sequenceId": 1,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test response command $COMMAND",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancedetails"></a>
## Get Compliance Details

- **Endpoint**: `getComplianceDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancedetails

Returns complete list of devices with each of its associated policy along with its compliance status counts which include compliant, violation and not applicable counts

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceDetails?apiKey=********&hideStandard=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| compolicyId | Unique identifier of the policy | long | - | No |
| resourceId | Unique identifier of the device | long | - | No |
| status | Used to filter data based on compliance status | - | ^(Compliant\|Violation\|notavailable)$ | No |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEResourcePoliciesTable,DEPoliciesStausTable,DEResourcePoliciesStausTable<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMCompliancePolicy__COMPPOLICY_NAME, Column Index: NCMCompliancePolicy__COMPPOLICY_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMResourceCompStatus__COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: Yes, Search: No
- Column Value: NCMResourcePolicyMap__CRITICAL_COUNT, Column Index: NCMResourcePolicyMap__CRITICAL_COUNT, Sortable: Yes, Search: Yes
- Column Value: NCMResourcePolicyMap__MAJOR_COUNT, Column Index: NCMResourcePolicyMap__MAJOR_COUNT, Sortable: Yes, Search: Yes
- Column Value: NCMResourcePolicyMap__WARNING_COUNT, Column Index: NCMResourcePolicyMap__WARNING_COUNT, Sortable: Yes, Search: Yes
- Column Value: NCMResourcePolicyMap__SUCCESS_COUNT, Column Index: NCMResourcePolicyMap__SUCCESS_COUNT, Sortable: Yes, Search: Yes
- Column Value: NCMResourceCompStatus__LAST_CHECKED_TIME, Column Index: NCMResourceCompStatus__LAST_CHECKED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 604,
            "cell": [
                604,
                "ncmd-CCC-D",
                "Test compliance policy",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        },
        {
            "id": 605,
            "cell": [
                605,
                "ncmd-AAA-B",
                ".clone",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpolicycompliancemetadatav2"></a>
## Get Policy Compliance Metadata V2

- **Endpoint**: `getComplianceDetails`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getComplianceDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicycompliancemetadatav2

Returns list all the associated policies for a specific device along with it's execution meta data including compliance status and other counts

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getComplianceDetails?apiKey=********&resourceId=201&hideStandard=true&compolicyId=101&status=Violation
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| compolicyId | Unique identifier of the policy | long | - | No |
| resourceId | Unique identifier of the device | long | - | No |
| status | Used to filter data based on compliance status | - | ^(Compliant\|Violation\|notavailable)$ | No |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEResCompStatusTable<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: COMPPOLICY_NAME, Column Index: NCMCompliancePolicy__COMPPOLICY_NAME, Sortable: Yes, Search: Yes
- Column Value: COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: Yes, Search: Yes
- Column Value: CRITICAL_COUNT, Column Index: NCMResourcePolicyMap__CRITICAL_COUNT, Sortable: Yes, Search: Yes
- Column Value: MAJOR_COUNT, Column Index: NCMResourcePolicyMap__MAJOR_COUNT, Sortable: Yes, Search: Yes
- Column Value: WARNING_COUNT, Column Index: NCMResourcePolicyMap__WARNING_COUNT, Sortable: Yes, Search: Yes
- Column Value: SUCCESS_COUNT, Column Index: NCMResourcePolicyMap__SUCCESS_COUNT, Sortable: Yes, Search: Yes
- Column Value: LAST_CHECKED_TIME, Column Index: NCMResourceCompStatus__LAST_CHECKED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "WARNING_COUNT": 0,
            "NOT_REQUIRED_COUNT": 0,
            "ATTENTION_COUNT": 0,
            "CRITICAL_COUNT": 1,
            "SUCCESS_COUNT": 0,
            "COMPLIANCE_STATUS": false,
            "RESOURCENAME": "ncmd-MMM-N",
            "LAST_CHECKED_TIME": "2025-11-19 14:09:07.674",
            "COMPPOLICY_NAME": "Test policy",
            "id": 602,
            "MAJOR_COUNT": 0,
            "RESOURCEID": 8
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpoliciesofapolicystandard"></a>
## Get Policies of a Policy Standard

- **Endpoint**: `getCompliancePoliciesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCompliancePoliciesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpoliciesofapolicystandard

Returns a list of compliance policies that are available in the given policy standard

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCompliancePoliciesList?apiKey=********&POLICY_STANDARD=CUSTOM
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_STANDARD | Indicates the policy standard | - | ^(ALL\|FAVOURITE\|CUSTOM\|CIS\|STIG\|HIPAA\|SOX)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NcmCompliancePolicyGroupResult<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCompliancePolicy__COMPPOLICY_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: COMPPOLICY_NAME, Column Index: NCMCompliancePolicy__COMPPOLICY_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMCompliancePolicy__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "attentionPercent": 0,
            "isCompCheckRunning": false,
            "TAGNAME": "[NA]",
            "notRequiredPercent": 0,
            "violationPercent": 100,
            "POLICY_STANDARD": "CUSTOM",
            "DESCRIPTION": "test description",
            "isDeviceAssociated": true,
            "COMPPOLICY_NAME": "Test policy",
            "id": 301,
            "isDisabled": false,
            "compliantPercent": 0,
            "ASSOCIATED_DEVICES": 1,
            "isRestricted": false
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpolicycolumnmodel"></a>
## Get Policy Column Model

- **Endpoint**: `getColModelForPolicy`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getColModelForPolicy`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicycolumnmodel

Returns the complete column model data for a given policy based the severity and compliance status

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getColModelForPolicy?apiKey=********&POLICY_ID=301&COMP_STATUS=VIOLATION,COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| SEVERITY | String separated by comma indicating the severities based on which the data will be filtered | - | (((CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)(,(CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)*)\|(ALL\|All) | No |
| COMP_STATUS | String separated by comma indicating the compliance status based on which the data will be filtered | - | (((COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)(,(COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)*)\|(ALL\|All) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "dataUrl": "",
    "identifier": ".opmGraph-details.ncm_table_ui",
    "listcolNamesList": "",
    "colModelList": [
        {
            "search": false,
            "hidden": true,
            "displayName": "id",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "id",
            "width": 0,
            "index": "id",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "displayName": "Device Name",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Device Name",
            "width": 150,
            "index": "Device Name",
            "sortable": false
        },
        {
            "formatter": "compPolicyPercentageFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Total Rule Results",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Total Rule Result",
            "width": 300,
            "index": "Total Rule Result",
            "sortable": false
        },
        {
            "search": false,
            "hidden": true,
            "displayName": "IpAddress",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "IpAddress",
            "width": 0,
            "index": "IpAddress",
            "sortable": false
        },
        {
            "formatter": "compRuleResultFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Test rule",
            "classes": "pointer",
... (截斷，完整共 94 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpolicyresultdata"></a>
## Get Policy Result Data

- **Endpoint**: `getCompliancePolicyResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCompliancePolicyResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicyresultdata

Returns a list of data containing compliance results of all the resources that are associated to the policy for all the rules that are associated to the policy

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCompliancePolicyResult?apiKey=********&POLICY_ID=301&COMP_STATUS=VIOLATION,COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| SEVERITY | String separated by comma indicating the severities based on which the data will be filtered | - | (((CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)(,(CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)*)\|(ALL\|All) | No |
| COMP_STATUS | String separated by comma indicating the compliance status based on which the data will be filtered | - | (((COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)(,(COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)*)\|(ALL\|All) | No |
| DEVICE_NAME | Hostname of the device used for filter | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "statusMsg": "Policy result data retrieval success",
    "records": 1,
    "page": 1,
    "rows": [
        {
            "attentionPercent": 0,
            "notRequiredPercent": 0,
            "Test rule": {
                "compResult": "VIOLATION",
                "isCompCheckRunning": false,
                "isManualReviewRequired": false,
                "ruleId": 901
            },
            "isDeviceAssociated": true,
            "IpAddress": "10.A.B.C",
            "violationPercent": 100,
            "id": "8",
            "compliantPercent": 0,
            "Device Name": "ncmd-AAA-B",
            "isEmptyData": false
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulegroupcolumnmodel"></a>
## Get Rule Group Column Model

- **Endpoint**: `getColModelForRuleGroup`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getColModelForRuleGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupcolumnmodel

Returns the complete column model data for a given rule group based the severity and compliance status

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getColModelForRuleGroup?apiKey=********&POLICY_ID=301&RULE_GROUP_ID=201&COMP_STATUS=VIOLATION,COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| SEVERITY | String separated by comma indicating the severities based on which the data will be filtered | - | (((CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)(,(CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)*)\|(ALL\|All) | No |
| COMP_STATUS | String separated by comma indicating the compliance status based on which the data will be filtered | - | (((COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)(,(COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)*)\|(ALL\|All) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "dataUrl": "",
    "identifier": ".opmGraph-details.ncm_table_ui",
    "listcolNamesList": "",
    "colModelList": [
        {
            "search": false,
            "hidden": true,
            "displayName": "id",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "id",
            "width": 0,
            "index": "id",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "displayName": "Device Name",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Device Name",
            "width": 150,
            "index": "Device Name",
            "sortable": false
        },
        {
            "formatter": "compPolicyPercentageFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Total Rule Results",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Total Rule Result",
            "width": 300,
            "index": "Total Rule Result",
            "sortable": false
        },
        {
            "search": false,
            "hidden": true,
            "displayName": "IpAddress",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "IpAddress",
            "width": 0,
            "index": "IpAddress",
            "sortable": false
        },
        {
            "formatter": "compRuleResultFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Test rule",
            "classes": "pointer",
... (截斷，完整共 94 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulegroupresultdata"></a>
## Get Rule Group Result Data

- **Endpoint**: `getComplianceRuleGroupResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceRuleGroupResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupresultdata

Returns a list of data containing compliance results of all the resources that are associated to the policy for all the rules that are associated to the rule group

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceRuleGroupResult?apiKey=********&POLICY_ID=301&RULE_GROUP_ID=201&COMP_STATUS=VIOLATION,COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| SEVERITY | String separated by comma indicating the severities based on which the data will be filtered | - | (((CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)(,(CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)*)\|(ALL\|All) | No |
| COMP_STATUS | String separated by comma indicating the compliance status based on which the data will be filtered | - | (((COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)(,(COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)*)\|(ALL\|All) | No |
| DEVICE_NAME | Hostname of the device used for filter | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": 1,
    "page": 1,
    "rows": [
        {
            "attentionPercent": 0,
            "notRequiredPercent": 0,
            "Test rule": {
                "compResult": "VIOLATION",
                "isCompCheckRunning": false,
                "isManualReviewRequired": false,
                "ruleId": 901
            },
            "isDeviceAssociated": true,
            "IpAddress": "10.D.C.B",
            "violationPercent": 100,
            "id": "8",
            "compliantPercent": 0,
            "Device Name": "ncmd-HHH-J",
            "isEmptyData": false
        }
    ],
    "message": "Rule group result data successfully retrieved",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcomplianceruleresult"></a>
## Get Compliance Rule Result

- **Endpoint**: `getComplianceRuleResult`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceRuleResult`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcomplianceruleresult

Returns a list of data containing compliance results of all the resources that are associated to the policy for the specific selected rule in the policy

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceRuleResult?apiKey=********&POLICY_ID=301&RULE_ID=901
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_ID | Unique identifier of the rule | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NcmComplianceRuleResult<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: Yes, Search: Yes
- Column Value: OSTYPE, Column Index: NCMResource__OSTYPE, Sortable: Yes, Search: Yes
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: CONSOLIDATE_RESULT, Column Index: NCMCompliancePolicyResult__CONSOLIDATE_RESULT, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "isCompCheckRunning": false,
            "isManualReviewRequired": false,
            "OSVERSION": "[NA]",
            "ADDRESS": "10.H.I.J",
            "RemediationDetails": "No remediation details available",
            "RESOURCENAME": "ncmd-LLL-M",
            "OSTYPE": "[NA]",
            "CONSOLIDATE_RESULT": "VIOLATION",
            "id": 8,
            "VENDORNAME": "HP"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="markorunmarkapolicyasfavourite"></a>
## Mark or Unmark a Policy as Favourite

- **Endpoint**: `addRemovePolicyAsFavourite`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/addRemovePolicyAsFavourite`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#markorunmarkapolicyasfavourite

Allows to add or remove a policy as favourite

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/addRemovePolicyAsFavourite?apiKey=********&POLICY_ID=301&ADD_AS_FAV=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| ADD_AS_FAV | Boolean value indicating if the policy is to be added as favourite or not | boolean | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Policy successfully marked as favourite.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulecompliancedetails"></a>
## Get Rule Compliance Details

- **Endpoint**: `getRuleCompliances`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleCompliances`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetails

Returns list of rules along with it's compliance status for a given policy of a device

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleCompliances?apiKey=********&resPolicyId=101&compliant=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resPolicyId | Unique identifier of the resource and policy mapping | long | - | yes |
| severity | Filters data based on the violation severity of the rule | - | ^(All)$ | No |
| compliant | Boolean value used to filter rules based on compliance status value is compliant or violated | boolean | - | No |
| details | Unused param | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DERuleViolantList,DERuleCompliantList,DEResPolicyRule<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMComplianceRule__COMPRULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMComplianceRule__COMPRULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMComplianceRule__COMPRULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMComplianceRule__COMPRULE_NAME, Column Index: NCMComplianceRule__COMPRULE_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMCompRuleGroup__COMPRULEGROUP_NAME, Column Index: NCMCompRuleGroup__COMPRULEGROUP_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__DESCRIPTION, Column Index: NCMComplianceRule__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__VIOLATION_SEVERITY, Column Index: NCMComplianceRule__VIOLATION_SEVERITY, Sortable: Yes, Search: Yes
- Column Value: NCMComplianceRule__REMEDIATION_DESCR, Column Index: NCMComplianceRule__REMEDIATION_DESCR, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 901,
            "cell": [
                901,
                "Test rule",
                "[NA]",
                "test description",
                "CRITICAL",
                "Click to view",
                "Click to view",
                "-1L",
                8,
                false
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulecompliancedetailsv2"></a>
## Get Rule Compliance Details V2

- **Endpoint**: `getRuleCompliances`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getRuleCompliances`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetailsv2

Returns a list of data containing rule details along with the compliance result data for the selected policy and resource or for the selected policy, rule group and resource

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getRuleCompliances?apiKey=********&resourceId=8&policyId=301&compStatus=VIOLATION,COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Unique identifier of the device | long | - | yes |
| policyId | Unique identifier of the policy | long | - | yes |
| ruleGroupId | Unique identifier of the rule group | long | - | No |
| severity | String separated by comma indicating the severities based on which the data will be filtered | - | (((CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)(,(CRITICAL\|Critical\|MAJOR\|Major\|WARNING\|Warning)+)*)\|(ALL\|All) | No |
| compStatus | String separated by comma indicating the compliance status based on which the data will be filtered | - | (((COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)(,(COMPLIANT\|Compliant\|VIOLATION\|Violation\|NOT_REQUIRED\|Not_required\|ATTENTION\|Attention)+)*)\|(ALL\|All) | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DeviceRuleResult<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMComplianceRule__COMPRULE_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMComplianceRule__COMPRULE_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMComplianceRule__COMPRULE_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: COMPRULE_NAME, Column Index: NCMComplianceRule__COMPRULE_NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMComplianceRule__DESCRIPTION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "statusMsg": "Rule compliance details retrieval success",
    "records": "1",
    "page": 1,
    "rows": [
        {
            "DESCRIPTION": "test description",
            "REMEDIATION_DESCR": "[NA]",
            "LAST_CHECKED_TIME": "2025-11-19 14:09:07.671",
            "CONSOLIDATE_RESULT": "VIOLATION",
            "id": 901,
            "VIOLATION_SEVERITY": "CRITICAL",
            "COMPRULE_NAME": "Test rule"
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="exportapolicyasxml"></a>
## Export a Policy as XML

- **Endpoint**: `exportPolicy`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/exportPolicy`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportapolicyasxml

Exports the selected policy in an XML format which can be used to import it in other servers. All the rule groups, rules and command templates will also be exported and imported.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/exportPolicy?apiKey=********&POLICY_IDS=[301,302]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_IDS | Unique identifier of the policies | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="exportrulegroupsasxml"></a>
## Export Rule Groups as XML

- **Endpoint**: `exportRuleGroup`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/exportRuleGroup`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportrulegroupsasxml

Exports the selected rule group in an XML format which can be used to import it in other servers. All the sub rule groups, rules and command templates will also be exported and imported.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/exportRuleGroup?apiKey=********&RULE_GROUP_IDS=[201,202]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_GROUP_IDS | Unique identifier of the rule groups | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="exportrulesasxml"></a>
## Export Rules as XML

- **Endpoint**: `exportRule`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/exportRule`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportrulesasxml

Exports the selected rule in an XML format which can be used to import it in other servers. All the command templates will also be exported and imported.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/exportRule?apiKey=********&RULE_IDS=[901,902]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_IDS | Unique identifier of the rules | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updaterulecompliancestatus"></a>
## Update Rule Compliance Status

- **Endpoint**: `updateRuleComplianceStatus`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/updateRuleComplianceStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updaterulecompliancestatus

Allows to manually update the compliance status for specific resource of a rule of a policy

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/updateRuleComplianceStatus?apiKey=********&POLICY_ID=301&RULE_ID=901&RESOURCE_ID=8&STATUS=COMPLIANT
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| POLICY_ID | Unique identifier of the policy | long | - | yes |
| RULE_ID | Unique identifier of the rule | long | - | yes |
| RESOURCE_ID | Unique identifier of the device | long | - | yes |
| STATUS | Indicates new status to update to | - | ^(COMPLIANT\|VIOLATION\|NOT_APPLICABLE\|APPLICABLE\|NOT_REQUIRED)$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Rule compliance status updated successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="enableapolicyorrulegrouporrule"></a>
## Enable a Policy or Rule Group or Rule

- **Endpoint**: `enableComplianceEntity`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/enableDisableComplianceEntity`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#enableapolicyorrulegrouporrule

Allows to enable a policy or rule group or rule which have been already disabled.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/enableDisableComplianceEntity?apiKey=********&SELECTED_ITEM=RULE_GROUP&SELECTED_ITEM_ID=[201]&IS_ENABLE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SELECTED_ITEM | Indicates the item which is to be enabled or disabled | - | ^(POLICY\|RULE_GROUP\|RULE)$ | yes |
| SELECTED_ITEM_ID | Unique identifier of the selected items | JSONArray | - | yes |
| IS_ENABLE | Boolean value indicating if the selected items are to be enabled or disabled | boolean | - | yes |

**範例回應** (HTTP 200)

```json
{
  "ENABLE": {
    "statusMsg": "Rule enabled successfully",
    "isSuccess": true
  }}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="disableapolicyorrulegrouporrule"></a>
## Disable a Policy or Rule Group or Rule

- **Endpoint**: `disableComplianceEntity`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/enableDisableComplianceEntity`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#disableapolicyorrulegrouporrule

Allows to disable a policy or rule group or rule. Disabling a rule will disable it from all the rule groups and policies where it has been associated

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/enableDisableComplianceEntity?apiKey=********&SELECTED_ITEM=RULE&SELECTED_ITEM_ID=[901]&IS_ENABLE=false
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SELECTED_ITEM | Indicates the item which is to be enabled or disabled | - | ^(POLICY\|RULE_GROUP\|RULE)$ | yes |
| SELECTED_ITEM_ID | Unique identifier of the selected items | JSONArray | - | yes |
| IS_ENABLE | Boolean value indicating if the selected items are to be enabled or disabled | boolean | - | yes |

**範例回應** (HTTP 200)

```json
{"DISABLE": {
    "statusMsg": "Rule disabled successfully",
    "isSuccess": true
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancepopuptable"></a>
## Get Compliance Popup Table

- **Endpoint**: `getCompliancePopupTable`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getCompliancePopupTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancepopuptable

Returns list resources that has filtered status as it's compliance status along with meta result data like success count, critical count etc,.

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getCompliancePopupTable?apiKey=********&status=Violation
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| status | Used to filter data based on compliance status | - | ^(Compliant\|Violation\|NA)$ | No |
| DG_ID | Unique identifier of the device group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "WARNING_COUNT": 0,
            "ATTENTION_COUNT": 0,
            "COMPLIANCE_STATUS": "VIOLATION",
            "CRITICAL_COUNT": 0,
            "SUCCESS_COUNT": 0,
            "RESOURCENAME": "ncmd-JJJ-K",
            "LAST_CHECKED_TIME": "2025-11-19 14:09:07.674",
            "id": 8,
            "NOT_APPLICABLE_COUNT": 0,
            "MAJOR_COUNT": 0
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getruleprerenderdata"></a>
## Get Rule Prerender Data

- **Endpoint**: `getRulePreRenders`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getRulePreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleprerenderdata

Returns all the prerender data of a rule

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getRulePreRenders?apiKey=********&COMPRULE_ID=901&IS_SAMPLE=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| COMPRULE_ID | Unique identifier of the rule | long | - | yes |
| IS_SAMPLE | Boolean value indicating if the rule is sample rule. By default it is false for the standard and custom rules. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "variables": [
        {
            "variableType": "USER_INPUT",
            "displayName": "",
            "name": "$globalVariable",
            "isGlobal": true,
            "description": "",
            "id": 1763532658567579,
            "value": "S+",
            "isUsed": true
        }
    ],
    "isStandard": false,
    "isManualReviewRequired": false,
    "isDistributed": false,
    "ruleType": "FLOW",
    "name": ".clone",
    "description": "test description",
    "groups": [
        {
            "trueLink": false,
            "scope": {
                "type": "STARTUP"
            },
            "falseLink": false,
            "id": 99761657597675,
            "operation": {
                "details": {},
                "type": "COMPLIANT"
            }
        },
        {
            "trueLink": 99761657669431,
            "scope": {
                "type": "STARTUP"
            },
            "falseLink": false,
            "id": 99761657666923,
            "operation": {
                "details": {},
                "type": "START"
            }
        },
        {
            "trueLink": 99761657597675,
            "scope": {
                "details": {
                    "commandTemplatedId": 301,
                    "selectedField": "",
                    "selectedVariable": ""
                },
                "type": "COMMAND_OUTPUT"
            },
            "falseLink": 99761657671237,
            "id": 99761657669431,
            "operation": {
                "details": {
                    "criteria": {
                        "criteriaList": [
... (截斷，完整共 96 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulegroupassociations"></a>
## Get Rule Group Associations

- **Endpoint**: `getRuleGroupAssociation`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleGroupAssociation`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupassociations

Returns all the available and associated rule groups and policies for the given rule group

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleGroupAssociation?apiKey=********&RULE_GROUP_ID=201
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "associatedPolicyIds": [
        305,
        301,
        302
    ],
    "statusMsg": "Rule group association details retrieval is success",
    "associatedRgIds": [],
    "isDistributed": false,
    "availableRuleGroups": [
        {
            "name": "Test RG 2",
            "ID": 303
        }
    ],
    "associatedPolicies": [
        {
            "name": "Test compliance policy",
            "ID": 305
        },
        {
            "name": "Test policy",
            "ID": 301
        },
        {
            "name": ".clone",
            "ID": 302
        }
    ],
    "associatedRuleGroups": [],
    "availablePolicies": [
        {
            "name": "Test Policy",
            "ID": 304
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getruleassociations"></a>
## Get Rule Associations

- **Endpoint**: `getRuleAssociation`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleAssociation`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleassociations

Returns all the available and associated rule groups and policies for the given rule

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleAssociation?apiKey=********&RULE_ID=901
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_ID | Unique identifier of the rule | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "associatedPolicyIds": [],
    "statusMsg": "Rule association details retrieval is success",
    "associatedRgIds": [],
    "isDistributed": false,
    "availableRuleGroups": [
        {
            "name": "Test rule group",
            "ID": 302
        },
        {
            "name": "Test RG 2",
            "ID": 303
        }
    ],
    "associatedPolicies": [],
    "associatedRuleGroups": [],
    "availablePolicies": [
        {
            "name": "Test Policy",
            "ID": 304
        },
        {
            "name": "Test compliance policy",
            "ID": 305
        },
        {
            "name": "Test policy",
            "ID": 301
        },
        {
            "name": ".clone",
            "ID": 302
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updaterulegroupassociations"></a>
## Update Rule Group Associations

- **Endpoint**: `ruleGroupAssociation`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/ruleGroupAssociation`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updaterulegroupassociations

Allows to associate the give rule group to selected rule groups and policies

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/ruleGroupAssociation?apiKey=********&RULE_GROUP_ID=201&SELECTED_POLICY_IDS=[301,302]&SELECTED_RG_IDS=[202,203]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_GROUP_ID | Unique identifier of the rule group | long | - | yes |
| SELECTED_POLICY_IDS | Unique identifier of the policies | JSONArray | - | No |
| SELECTED_RG_IDS | Unique identifier of the rule groups | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Successfully updated Rule Group associations.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updateruleassociations"></a>
## Update Rule Associations

- **Endpoint**: `ruleAssociation`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/ruleAssociation`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updateruleassociations

Allows to associate the give rule to selected rule groups and policies

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/ruleAssociation?apiKey=********&RULE_ID=901&SELECTED_POLICY_IDS=[301,302]&SELECTED_RG_IDS=[201,202]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RULE_ID | Unique identifier of the rule | long | - | yes |
| SELECTED_POLICY_IDS | Unique identifier of the policies | JSONArray | - | No |
| SELECTED_RG_IDS | Unique identifier of the rule groups | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Rule association updated successfully.","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getunassociatedpolicieslist"></a>
## Get Unassociated Policies List

- **Endpoint**: `getComplianceList`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getComplianceList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getunassociatedpolicieslist

Returns list of policies that are not associated to the selected device or device group

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getComplianceList?apiKey=********&ASSOCIATION=false&RESOURCEID=8
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ASSOCIATION | Boolean value used to filter result data based on device or device group association | boolean | - | No |
| RESOURCEID | Unique identifier of the device | long | - | No |
| DG_ID | Unique identifier of the device group | long | - | No |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = Compliance,DECompliancesList,DECompAssoList,DECompliancePolicyList,DECustomCompPolicyList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCompliancePolicy__COMPPOLICY_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMCompliancePolicy__COMPPOLICY_NAME, Column Index: NCMCompliancePolicy__COMPPOLICY_NAME, Sortable: Yes, Search: Yes
- Column Value: NCMCompliancePolicy__DESCRIPTION, Column Index: NCMCompliancePolicy__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMCompliancePolicy__CONFIG_TYPE, Column Index: NCMCompliancePolicy__CONFIG_TYPE, Sortable: Yes, Search: Yes
- Column Value: NCMCompliancePolicy__CREATED_BY, Column Index: NCMCompliancePolicy__CREATED_BY, Sortable: Yes, Search: Yes
- Column Value: NCMCompliancePolicy__LAST_MODIFIED_BY, Column Index: NCMCompliancePolicy__LAST_MODIFIED_BY, Sortable: Yes, Search: Yes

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
                ".clone",
                "test description",
                "RUNNING",
                "admin",
                "admin",
                "",
                "",
                "[NA]",
                false
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getlistofcompliancerulegroupsv1"></a>
## Get List of Compliance Rule Groups v1

- **Endpoint**: `getComplianceGroupsV1`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceGroups`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getlistofcompliancerulegroupsv1

Returns complete list of compliance groups

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceGroups?apiKey=********&hideStandard=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 303,
            "cell": [
                303,
                "Test RG 2",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 305,
            "cell": [
                305,
                "Test Rule group",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "Test rule group",
                "test description",
                "admin",
                "admin",
                "[NA]"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancedetailsv1"></a>
## Get Compliance Details v1

- **Endpoint**: `getComplianceDetailsV1`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getComplianceDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancedetailsv1

Returns complete list of devices with each of its associated policy along with its compliance status counts which include compliant, violation and not applicable counts

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getComplianceDetails?apiKey=********&hideStandard=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| compolicyId | Unique identifier of the policy | long | - | No |
| resourceId | Unique identifier of the device | long | - | No |
| status | Used to filter data based on compliance status | - | ^(Compliant\|Violation\|notavailable)$ | No |
| hideStandard | Boolean value indicating if standard items are to be hidden in the result data | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 604,
            "cell": [
                604,
                "ncmd-u22-1",
                "Test compliance policy",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        },
        {
            "id": 605,
            "cell": [
                605,
                "ncmd-u22-1",
                ".clone",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        },
        {
            "id": 602,
            "cell": [
                602,
                "ncmd-u22-1",
                "Test policy",
                true,
                0,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                true,
                8,
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getrulecompliancedetailsv1"></a>
## Get Rule Compliance Details v1

- **Endpoint**: `getRuleCompliancesV1`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getRuleCompliances`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetailsv1

Returns list of rules along with it's compliance status for a given policy of a device

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getRuleCompliances?apiKey=********&resPolicyId=101&compliant=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resPolicyId | Unique identifier of the resource and policy mapping | long | - | yes |
| severity | Filters data based on the violation severity of the rule | - | ^(All)$ | No |
| compliant | Boolean value used to filter rules based on compliance status value is compliant or violated | boolean | - | No |
| details | Unused param | boolean | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 901,
            "cell": [
                901,
                "Test rule",
                "[NA]",
                "test description",
                "CRITICAL",
                "Click to view",
                "Click to view",
                "-1L",
                8,
                false
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="associatepolicies"></a>
## Associate Policies

- **Endpoint**: `exeAssociatePolicies`
- **Method**: `POST`
- **Path**: `/api/json/v2/ncmcompliance/exeAssociatePolicies`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepolicies

Allows to associate a device or device group to the selected policies

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/exeAssociatePolicies?apiKey=********&ASSIGNED_POLICIES=[301,302]&RESOURCEID=8
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ASSIGNED_POLICIES | Unique identifier of the policies | JSONArray | - | No |
| RESOURCEID | Unique identifier of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Selected policies associated to the device successfully.",
    "isSuccess": true
  }
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="associatepoliciesandruncompliancecheck"></a>
## Associate Policies and Run Compliance Check

- **Endpoint**: `exeAssociatePolicies`
- **Method**: `POST`
- **Path**: `/api/json/v2/ncmcompliance/exeAssociatePolicies`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepoliciesandruncompliancecheck

Allows to associate a device or device group to the selected policies

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/exeAssociatePolicies?apiKey=********&ASSIGNED_POLICIES=[301,302]&DG_ID=8&RUNCOMPCHECK_STATUS=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ASSIGNED_POLICIES | Unique identifier of the policies | JSONArray | - | No |
| DG_ID | Unique identifier of the device group | long | - | No |
| RUNCOMPCHECK_STATUS | Boolean value to run compliance check | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "Selected policies associated to the device group successfully. Compliance check operation is in progress.", 
    "isSuccess": true 
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addrulegroupprerenderdata"></a>
## Add Rule Group Prerender Data

- **Endpoint**: `getRuleGroupPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getRuleGroupPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#addrulegroupprerenderdata

Returns all the prerender data for add operations of rule group

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getRuleGroupPreRenders?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "addRuleGroup": {
    "allRuleGroups": [
      {
        "ruleGroupName": "Test rule group",
        "ruleGroupId": 302
      },
      {
        "ruleGroupName": "Test RG 2",
        "ruleGroupId": 303
      },
      {
        "ruleGroupName": "Test Rule group",
        "ruleGroupId": 305
      }
    ],
    "allRules": [
      {
        "ruleName": "Test rule",
        "ruleId": 901
      },
      {
        "ruleName": ".clone",
        "ruleId": 902
      },
      {
        "ruleName": "Test compliance rule",
        "ruleId": 904
      }
    ]
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editrulegroupprerenderdata"></a>
## Edit Rule Group Prerender Data

- **Endpoint**: `getRuleGroupPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getRuleGroupPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editrulegroupprerenderdata

Returns all the prerender data for edit operations of rule group

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getRuleGroupPreRenders?apiKey=********&COMPRULEGROUP_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| COMPRULEGROUP_ID | Unique identifier of the rule group | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
  "editRuleGroup": {
    "ruleGroupId": 305,
    "ruleGroupName": "Test Rule group",
    "ruleGroupDesc": "[NA]",
    "isStandard": false,
    "isDistributed": false,
    "associatedRuleGroups": [
      302
    ],
    "associatedRules": [],
    "allRuleGroups": [
      {
        "ruleGroupName": "Test rule group",
        "ruleGroupId": 302
      },
      {
        "ruleGroupName": "Test RG 2",
        "ruleGroupId": 303
      }
    ],
    "allRules": [
      {
        "ruleName": "Test rule",
        "ruleId": 901
      },
      {
        "ruleName": ".clone",
        "ruleId": 902
      },
      {
        "ruleName": "Test compliance rule",
        "ruleId": 904
      }
    ]
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editpolicyprerenderdata"></a>
## Edit Policy Prerender Data

- **Endpoint**: `getPolicyPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getPolicyPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editpolicyprerenderdata

Returns all the prerender data for edit operations of policy

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getPolicyPreRenders?apiKey=********&COMPPOLICY_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| COMPPOLICY_ID | Unique identifier of the policy | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
 "editPolicy": {
    "resourceAssociationDetails": {
      "deviceAssociationDetails": {
        "deviceFilterId": 602,
        "selectedDeviceIds": [8],
        "selectedDeviceList": [
          { "name": "ncmd-LLL-K", "ID": "8" }
        ]
      }
    },
    "policyDetails": {
      "policyId": 301,
      "policyName": "Test policy",
      "policyDesc": "test description",
      "isStandard": false,
      "isDistributed": false,
      "isDisabled": false,
      "isRestricted": false,
      "autoRemediate": false,
      "configType": "RUNNING",
      "violationCriteria": "ANY_FAILURE"
    },
    "autoRemResourceAssociationDetails": {},
    "ruleGroupRuleAssociationDetails": {
      "selectedRuleGroupIds": [302],
      "selectedRuleIds": [901],
      "selectedRuleGroupList": [
        { "name": "Test rule group", "ID": "302" }
      ],
      "selectedRuleList": [
        { "name": "Test rule", "ID": "901" }
      ],
      "availableRuleGroupList": [
        { "name": "Test RG 2", "ID": "303" },
        { "name": "Test Rule group", "ID": "305" }
      ],
      "availableRuleList": [
        { "name": ".clone", "ID": "902" },
        { "name": "Test compliance rule", "ID": "904" }
      ]
    },
    "availableResourceDetails": {
      "availableDeviceGroupList": [
        { "name": "All Devices Group", "ID": "1" },
        { "name": "Backup Failure Group", "ID": "4" },
        { "name": "CiscoRouter Group", "ID": "2" },
        { "name": "CiscoSwitch Group", "ID": "3" }
      ],
      "availableDeviceList": [
        { "name": "192.A.B.C", "ID": "3" }
      ]
    }
  }
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addpolicyprerenderdetails"></a>
## Add Policy Prerender Details

- **Endpoint**: `getPolicyPreRenders`
- **Method**: `GET`
- **Path**: `/api/json/v2/ncmcompliance/getPolicyPreRenders`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#addpolicyprerenderdetails

Returns all the prerender data for add operations of policy

**範例 URL**

```
http://localhost:8060/api/json/v2/ncmcompliance/getPolicyPreRenders?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"addPolicy": {
    "policyDetails": {
      "autoRemediate": false,
      "configType": "RUNNING",
      "violationCriteria": "ANY_FAILURE"
    },
    "ruleGroupRuleAssociationDetails": {
      "availableRuleGroupList": [
        { "name": "Test rule group", "ID": "302" },
        { "name": "Test RG 2", "ID": "303" },
        { "name": "Test Rule group", "ID": "305" }
      ],
      "availableRuleList": [
        { "name": "Test rule", "ID": "901" },
        { "name": ".clone", "ID": "902" },
        { "name": "Test compliance rule", "ID": "904" }
      ]
    },
    "availableResourceDetails": {
      "availableDeviceGroupList": [
        { "name": "All Devices Group", "ID": "1" },
        { "name": "Backup Failure Group", "ID": "4" },
        { "name": "CiscoRouter Group", "ID": "2" },
        { "name": "CiscoSwitch Group", "ID": "3" }
      ],
      "availableDeviceList": [
        { "name": "192.A.B.C", "ID": "3" }
      ]
    }
  }}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getresourcepolicyinformation"></a>
## Get Resource Policy Information

- **Endpoint**: `getResPolicyInfo`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getResPolicyInfo`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getresourcepolicyinformation

Returns all the details related to the specific resource and policy from snapshot

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getResPolicyInfo?apiKey=********&snapType=ConfigResCompliance&resPolicyId=605
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| snapType | Snapshot Name | - | ^(ConfigResCompliance)$ | No |
| resPolicyId | Unique identifier of the resource and policy mapping | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "LastCheckedAt": "Nov 19, 2025 15:01 PM",
    "Warning": 0,
    "Major": 0,
    "ComplianceStatus": false,
    "ResourceName": "ncmd-MMM-N",
    "snapDetails": {
        "snapList": [
            {
                "indexCount": 0,
                "ondemandWidget": false,
                "refresh": false,
                "type": "ResPolicySummary",
                "sizex": 10,
                "expand": false,
                "apiurl": "/client/api/json/ncmcompliance/getResPolicyInfo",
                "rowNum": 1,
                "parameter": "resPolicyId",
                "isEnabled": true,
                "colNum": 1,
                "name": "ncm.respolicy.summary",
                "header": false,
                "id": 416,
                "snapid": 416,
                "expandtime": false,
                "parameters": [],
                "sizey": 10,
                "timeSelection": false,
                "desc": "webclient.snapshot.name.Device.Policy.Summary"
            },
            {
                "indexCount": 1,
                "ondemandWidget": false,
                "refresh": false,
                "type": "Remotegrid",
                "sizex": 5,
                "expand": false,
                "apiurl": "/client/api/json/ncmcompliance/getRuleCompliances",
                "rowNum": 11,
                "parameter": "resPolicyId",
                "isEnabled": true,
                "colNum": 1,
                "name": "ncm.resource.violations",
                "header": true,
                "id": 417,
                "snapid": 417,
                "snapshotData": {
                    "colModelList": [
                        {
                            "formatter": "",
                            "search": "",
                            "hidden": true,
                            "classes": "",
                            "searchtype": "",
                            "name": "id",
                            "width": "",
                            "index": "id",
                            "sortable": ""
                        },
                        {
... (截斷，完整共 369 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcentralpolicieslist"></a>
## Get Central Policies List

- **Endpoint**: `getCentralComplianceList`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCentralComplianceList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcentralpolicieslist

Returns list of devices along with its compliance status data. Used only in central servers

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCentralComplianceList?apiKey=********&Status=VIOLATION
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| Status | Used to filter data based on compliance status | String | - | No |
| DG_ID | Unique identifier of the device group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEComplianceCentralList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMResourceCompStatus__COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: No, Search: No
- Column Value: NCMResourceCompStatus__LAST_CHECKED_TIME, Column Index: NCMResourceCompStatus__LAST_CHECKED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "id": 10000000003,
            "cell": [
                10000000003,
                "CiscoRouter140.manageenginge.com",
                "C2951",
                "CISCO2951/K9",
                "VIOLATION",
                "2025-11-19 17:01:13.495",
                "P1"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancepolicyviolations"></a>
## Get Compliance Policy Violations

- **Endpoint**: `getCompliancePolicyViolations`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCompliancePolicyViolations`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancepolicyviolations

Returns list of policy with compliance data which includes count of rules of that policy that are compliant, and in case of violation, counts of critical, major and warning

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCompliancePolicyViolations?apiKey=********&ResourceId=8
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ResourceId | Unique identifier of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DECompliancePolicyViolationList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCompliancePolicy__COMPPOLICY_NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCompliancePolicy__COMPPOLICY_NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMCompliancePolicy__COMPPOLICY_NAME, Column Index: NCMCompliancePolicy__COMPPOLICY_NAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "page": 1,
    "rows": [
        {
            "id": 305,
            "cell": [
                "305",
                "Test compliance policy",
                "1",
                "0",
                "0",
                "0"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvgridseveritycount"></a>
## Get FV Grid Severity Count

- **Endpoint**: `getFirmwareVulnerabilityGridSeverityCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmwareVulnerabilityGridSeverityCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvgridseveritycount

Retrieves a summary of firmware vulnerabilities detected across network devices, grouped by device group.
The response provides overall counts of vulnerabilities—including severity breakdowns (such as “critical” and “exploit” counts)—and supports metadata for device group selection, enabling integration with dashboards, reports, and vulnerability management views.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmwareVulnerabilityGridSeverityCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
        },
        {
            "value": "Backup Failure Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Chennai Devices Group",
            "key": "306",
            "selected": false
        },
        {
            "value": "Chennai DG",
            "key": "307",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "6",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "5",
            "selected": false
        },
        {
            "value": "Cisco Only Group",
            "key": "305",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        }
    ],
    "exploitCount": 2,
    "DG_DESCRIPTION": {
        "1": "ncm.default_devicegroup.description",
        "2": "ncm.ciscorouter_group.description",
        "4": "This device group contains all the backup failed devices",
        "5": "ncm.devicegroup.cisco.ios.desc",
        "6": "ncm.devicegroup.cisco.asa.desc",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
... (截斷，完整共 70 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdetails"></a>
## Get FV Details

- **Endpoint**: `getFirmVulnDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdetails

Fetches firmware vulnerability details

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnDetails?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Filter by exploit presence: true or false | boolean | - | No |
| pageNo | Page number for paginated results. | int | - | No |
| viewsPerPage | Number of records per page | int | - | No |
| searchkey | Keyword search for CVE identifiers (e.g., CVE-2021-12345). | - | ^[p{L}p{N}-]+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "records": 10,
    "total_rec": 426,
    "details": [
        {
            "severity": "Critical",
            "summary": "JSA series devices or virtual machines with JSA software releases: 2013.2, 2014.1, 2014.2 and STRM series devices or virtual machines with STRM software releases: 2012.1, 2013.1, 2013.2",
            "devicecount": 2,
            "cveid": "CVE-2010-5298",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1099,
            "url": [
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
                "https://supportportal.juniper.net/s/article/2014-08-Security-Bulletin-Juniper-Secure-Analytics-JSA-Security-Threat-Response-Manager-STRM-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=KB29195",
                "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
                "https://nvd.nist.gov/vuln/detail/CVE-2010-5298"
            ]
        },
        {
            "severity": "Critical",
            "summary": "OpenSSL ECDSA nonce disclosure via cache side-channel attacks vulnerability.",
            "devicecount": 2,
            "cveid": "CVE-2014-0076",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1843,
            "url": [
                "https://supportportal.juniper.net/s/article/2014-11-Security-Bulletin-CTPOS-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
                "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
                "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
                "https://nvd.nist.gov/vuln/detail/CVE-2014-0076"
            ]
        },
        {
            "severity": "Critical",
            "summary": "OpenSSL does not properly restrict processing of ChangeCipherSpec messages aka the CCS Injection vulnerability.",
            "devicecount": 2,
            "cveid": "CVE-2014-0224",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1849,
            "url": [
                "https://supportportal.juniper.net/s/article/2014-11-Security-Bulletin-CTPOS-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
... (截斷，完整共 196 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getncmfvlistallsubgrid"></a>
## Get NCM FV List All Sub Grid

- **Endpoint**: `getNCMFirmwareVulListAllSubGrid`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getncmfvlistallsubgrid

Retrieves a list of all devices affected by a specific firmware vulnerability (specified by vulnerability ID).
The response provides details for each device/resource, including model, vendor, firmware version, host name, patch info, and vulnerability state.
This API is useful for drilling down from a vulnerability summary to the specific devices impacted, enabling targeted remediation and reporting.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid?apiKey=********&vulId=942
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| vulId | The unique identifier of the firmware vulnerability | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "Series": "[NA]",
            "resourceID": "2",
            "Version": "[NA]",
            "Model": "[NA]",
            "STATE": "Reported",
            "Vendor": "Fortinet",
            "vulid": "942",
            "HostName": "10.5.X.X",
            "PATCH": "Patch finding not supported for this vendor",
            "PATCH_ID": 13146782
        },
        {
            "Series": "[NA]",
            "resourceID": "4",
            "Version": "[NA]",
            "Model": "[NA]",
            "STATE": "Reported",
            "Vendor": "Juniper",
            "vulid": "376",
            "HostName": "10.5.X.X",
            "PATCH_ID": 13146782,
            "PATCH": "14.1R1"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvlastupdatedetails"></a>
## Get FV Last Update Details

- **Endpoint**: `getFVLastUpdatedDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFVLastUpdatedDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlastupdatedetails

Retrieves the last and next scheduled update times, current sync status messages, and database sync configuration for the firmware vulnerability database.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFVLastUpdatedDetails?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "nextUpdateTime_monthDay": "Nov 16, 2025",
    "stratusConnFailure": "false",
    "lastUpdateStatus": "SUCCESS",
    "nextUpdateTime_time": "03:00:00",
    "lastUpdateTime": "Nov 12, 2025 03:00:00",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="savefvcvestatevalues"></a>
## Save FV Cve State Values

- **Endpoint**: `saveFirmwareVulnerabilityCveStateValues`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savefvcvestatevalues

Saves or updates the state/status of one or more firmware vulnerabilities (CVEs) for network devices.
This endpoint allows you to set the vulnerability status to values such as "Reported," "Confirmed," "Resolution planned," "Resolved," or "Not applicable" for tracking and remediation workflows.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues?apiKey=********&STATEDETAILS=[{vulid:1099,state:Resolved},{vulid:1843,state:Confirmed}]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| STATEDETAILS | An array of vulnerability state objects. Each object must include.<br>vulid - Unique identifier of the firmware vulnerability<br>state - Vulnerability status. Allowed: `Reported`, `Confirmed`, `Resolution planned`, `Resolved`, `Not applicable`<br>Eg:<br>[ { "vulid": 1099, "state": "Resolved" }, { "vulid": 1843, "state": "Confirmed" }<br>] | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcvedetailsforfvcvesearchtool"></a>
## Get Cve Details For FV Cve Search Tool

- **Endpoint**: `getCveDetailsForFirmwareVulnerabilityCveSearchTool`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfvcvesearchtool

This API initiates a search process for detailed information about firmware vulnerabilities using specific criteria—such as CVE ID, vendor, OS type, or OS version.
Upon submitting a search request, the API processes the input and returns a status indicating completion. The actual search results are delivered asynchronously via a webhook, including affected versions and additional vulnerability details.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool?apiKey=********&CVE_ID=CVE-2010-5298
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CVE_ID | Unique CVE identifier to search | String | - | No |
| resourceId | Resource ID on which the operation was performed | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"isProcessCompleted":false}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="stopcvesearchtool"></a>
## Stop Cve Search Tool

- **Endpoint**: `stopCveSearchTool`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/stopCveSearchTool`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#stopcvesearchtool

This Api cancels any ongoing search operation started via the CVE search tool

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/stopCveSearchTool?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"isSuccess":true,"msg":"Search is stopped"}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcvegriddetailsforsearch"></a>
## Get Cve Grid Details For Search

- **Endpoint**: `getCveGridDetailsForSearchTool`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCveGridDetailsForSearchTool`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvegriddetailsforsearch

Returns key details about matched CVEs including summary, severity, base score, affected products, vulnerability type, and external reference URLs, enabling efficient lookup and triage for vulnerability management.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCveGridDetailsForSearchTool?apiKey=********&searchStr=CVE-2023-12345
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| searchStr | Keyword search string (CVE ID, summary, vendor, etc.) | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "LAST_UPDATED_DATE": "Aug 14, 2025 00:00:00",
    "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
    "PUBLISHED_DATE": "Aug 14, 2025 00:00:00",
    "BASESCORE2": 8.6,
    "SEVERITYNAME": "Important",
    "VULTYPE": [
        "Denial Of Service"
    ],
    "URL": [
        "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ftd-ios-dos-DOESHWHy"
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdashboardtable"></a>
## Get FV Dashboard Table

- **Endpoint**: `getFirmwareVulnerabilityDashBoardTable`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmwareVulnerabilityDashBoardTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdashboardtable

Returns summary details for each vulnerability, such as CVE ID, base score, severity, exploit status, and affected device count.
Supports filtering the vulnerabilities list by severity.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmwareVulnerabilityDashBoardTable?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmwareVulnerabilityDashBoard<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMFVVULNERABILITYDETAILS__CVEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMFVVULNERABILITYDETAILS__CVEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMFVVULNERABILITYDETAILS__CVEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMFVVULNERABILITYDETAILS__CVEID, Column Index: NCMFVVULNERABILITYDETAILS__CVEID, Sortable: No, Search: No
- Column Value: NCMFVVULNERABILITYDETAILS__BASESCORE2, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: No, Search: No
- Column Value: NCMFVSeverityDetails__SEVERITYID, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: No, Search: No
- Column Value: ExploitStatus, Column Index: ExploitStatus, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 23,
    "records": "227",
    "page": 1,
    "rows": [
        {
            "cell": [
                1099,
                "CVE-2010-5298",
                10,
                4,
                false,
                2
            ]
        },
        {
            "cell": [
                1843,
                "CVE-2014-0076",
                10,
                4,
                false,
                2
            ]
        },
        {
            "cell": [
                1849,
                "CVE-2014-0224",
                10,
                4,
                false,
                2
            ]
        },
        {
            "cell": [
                27957,
                "CVE-2015-1158",
                10,
                4,
                false,
                2
            ]
        },
        {
            "cell": [
                2666,
                "CVE-2016-1279",
                10,
                4,
                false,
                2
            ]
        },
        {
            "cell": [
                27795,
                "CVE-2011-1944",
                9.8,
... (截斷，完整共 107 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvgrid"></a>
## Get FV Grid

- **Endpoint**: `getFirmVulnGrid`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnGrid`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvgrid

Retrieves a paginated grid of firmware vulnerabilities, including CVE IDs, severity scores, vulnerability types, exploit status, and affected device counts.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnGrid?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmwVulnGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMFVVULNERABILITYDETAILS__CVEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMFVVULNERABILITYDETAILS__CVEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMFVVULNERABILITYDETAILS__CVEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMFVVULNERABILITYDETAILS__CVEID, Column Index: NCMFVVULNERABILITYDETAILS__CVEID, Sortable: No, Search: No
- Column Value: NCMFVVULNERABILITYDETAILS__BASESCORE2, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: No, Search: No
- Column Value: NCMFVSeverityDetails__SEVERITYID, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": 10,
    "page": 1,
    "rows": [
        {
            "cell": [
                29040,
                "CVE-2021-23839",
                3.7,
                1,
                [
                    "Not Defined"
                ],
                false,
                2
            ]
        },
        {
            "cell": [
                29538,
                "CVE-2024-2511",
                3.7,
                1,
                [
                    "Denial Of Service"
                ],
                false,
                2
            ]
        },
        {
            "cell": [
                2203,
                "CVE-2015-0209",
                2.6,
                1,
                [
                    "Gain privileges"
                ],
                false,
                2
            ]
        },
        {
            "cell": [
                2206,
                "CVE-2015-0287",
                2.6,
                1,
                [
                    "Cross Site Scripting"
                ],
                false,
                2
            ]
        },
        {
            "cell": [
                2207,
... (截斷，完整共 137 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getsnapshotfvdetails"></a>
## Get Snap Shot FV Details

- **Endpoint**: `getSnapshotFirmwareVulnerabilityDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getsnapshotfvdetails

Retrieves a snapshot listing of firmware vulnerabilities affecting a specific device/resource.
For the provided resource ID, the response includes paginated vulnerability records with CVE details, vulnerability type, score, severity, and firmware version.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails?apiKey=********&resourceId=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 10,
    "records": "92",
    "page": 1,
    "rows": [
        {
            "cell": [
                305,
                "CVE-2017-12240",
                "CVE-2017-12240",
                [
                    "Denial Of Service"
                ],
                9.8,
                "Critical",
                "15.4(3)M8"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3198",
                "CVE-2020-3198",
                [
                    "Execute Code"
                ],
                9.8,
                "Critical",
                "15.6(3)M2a"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3258",
                "CVE-2020-3258",
                [
                    "Execute Code"
                ],
                9.8,
                "Critical",
                "15.6(3)M2a"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2025-20363",
                "CVE-2025-20363",
                [],
                9,
                "Critical",
                "NA"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3205",
                "CVE-2020-3205",
... (截斷，完整共 1197 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcvedetailsforfv"></a>
## Get Cve Details For FV

- **Endpoint**: `getCveDetailsForFirmwareVulnerability`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfv

Retrieves comprehensive details for a specified CVE (Common Vulnerabilities and Exposures) ID related to firmware vulnerabilities.
The response includes summary, affected devices, vulnerability state, severity, score, update dates, comments, and reference URLs to aid vulnerability research and remediation tracking.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability?apiKey=********&CVEID=CVE-2010-5298
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CVEID | Unique identifier of CVE | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "LAST_UPDATED_DATE": "Mar 28, 2015 02:50:00",
    "Vulnerable_devices_ID": 942,
    "SUMMARY": "JSA series devices or virtual machines with JSA software releases: 2013.2, 2014.1, 2014.2 and STRM series devices or virtual machines with STRM software releases: 2012.1, 2013.1, 2013.2",
    "CVEID": "CVE-2010-5298",
    "PUBLISHED_DATE": "Jun 06, 2014 05:40:00",
    "BASESCORE2": 10,
    "STATE": "Resolved",
    "SEVERITYNAME": "Critical",
    "COMMENT": "[NA]",
    "URL": [
        "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
        "https://supportportal.juniper.net/s/article/2014-08-Security-Bulletin-Juniper-Secure-Analytics-JSA-Security-Threat-Response-Manager-STRM-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
        "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
        "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
        "http://kb.juniper.net/InfoCenter/index?page=content&id=KB29195",
        "https://nvd.nist.gov/vuln/detail/CVE-2010-5298"
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcveaffecteddevicedetails"></a>
## Get Cve Affected Device Details

- **Endpoint**: `getCveAffectedDeviceDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getCveAffectedDeviceDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcveaffecteddevicedetails

Retrieves a list of devices affected by a specific firmware vulnerability, based on the provided CVE ID.
The response includes paginated details for each matched device such as resource ID, IP/hostname, vendor, firmware version, patch version, and vulnerability state.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getCveAffectedDeviceDetails?apiKey=********&CVEID=CVE-2010-5298
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CVEID | Unique identifier of CVE | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmwareVulnerabilityCveDetailsGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: No, Search: No
- Column Value: NCMVendor__VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: VULNERABLEDEVICES__STATE, Column Index: VULNERABLEDEVICES__STATE, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "cell": [
                942,
                2,
                "10.5.X.X",
                "Fortinet",
                "[NA]",
                "[NA]",
                "[NA]",
                "Patch finding not supported for this vendor",
                "Resolved",
                "Resolved"
            ]
        },
        {
            "cell": [
                376,
                4,
                "10.5.X.X",
                "Juniper",
                "[NA]",
                "[NA]",
                "[NA]",
                "14.1R1",
                "Reported",
                "Reported"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="startfvsyncprocess"></a>
## Start FV Sync Process

- **Endpoint**: `startFirmwareVulDataSyncProcess`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/startFirmwareVulDataSyncProcess`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#startfvsyncprocess

Initiates synchronization of firmware vulnerability data with the NCM Data Center.
This API should be used to trigger an immediate sync to update the local vulnerability information with the latest available data from NCM Data Center.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/startFirmwareVulDataSyncProcess?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{"showMsg":true,"isSuccess":true,"status":""}
```

> Rate limit: 5 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="setfvperiodicupdatetime"></a>
## Set FV Periodic Update Time

- **Endpoint**: `setFirmwareVulnerabilityPeriodicUpdateTime`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#setfvperiodicupdatetime

Sets the scheduled periodic update time for firmware vulnerability data synchronization.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime?apiKey=********&newTime=03:04:00
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| newTime | Scheduled update time (format: `HrsMinSec`). E.g., `03:04:00` for 3:04:00 AM. | - | ^([01][0-9]\|2[0-3]):([0-5][0-9]):([0-5][0-9])$ | yes |

**範例回應** (HTTP 200)

```json
{"nextScheduleTime":"Nov 16, 2025 03:04:00","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="savecommentvalcvedetails"></a>
## Save Comment Val Cve Details

- **Endpoint**: `saveCommentValCveDetails`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/saveCommentValCveDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savecommentvalcvedetails

Adds a user comment to a specific CVE record in the firmware vulnerability database. This API is used to annotate CVE entries with custom comments for tracking, notes, internal review, or operational documentation.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/saveCommentValCveDetails?apiKey=********&cveId=CVE-2021-23839&comment=Review%20required%20for%20this%20CVE
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| cveId | Unique identifier of CVE | String | - | yes |
| comment | Comment text to save for the CVE. Max length: 500 characters. | String | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdevicereporttable"></a>
## Get FV Device Report Table

- **Endpoint**: `getFirmVulDeviceReportTable`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulDeviceReportTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicereporttable

Retrieves data of devices and their associated counts of firmware vulnerabilities by severity (Critical, Important, Moderate, Low).
Supports filtering by exploit presence and device group for targeted security analysis and reporting.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDeviceReportTable?apiKey=********&EXPLOIT=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                4,
                72,
                16,
                0
            ]
        },
        {
            "cell": [
                2,
                "10.5.X.X",
                31,
                120,
                173,
                10
            ]
        },
        {
            "cell": [
                4,
                "10.5.X.X",
                31,
                120,
                173,
                10
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvversiondashtable"></a>
## Get FV Version Dash Table

- **Endpoint**: `getFirmVulVersionDashTable`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulVersionDashTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversiondashtable

Returns a list of firmware vulnerability information, grouped by vendor and version, including the number of vulnerabilities and affected devices for each combination.The response includes vendor name, version, total vulnerabilities, and device count for each entry.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulVersionDashTable?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulVersionDashGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMVendor__VENDORNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMVendor__VENDORNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMVendor__VENDORNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMVendor__VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: No, Search: No
- Column Value: NCMResource__OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "cell": [
                "Cisco",
                "15.4(3)M5",
                92,
                1
            ]
        },
        {
            "cell": [
                "Fortinet",
                "[NA]",
                334,
                1
            ]
        },
        {
            "cell": [
                "Juniper",
                "[NA]",
                334,
                1
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvcveseveritystatus"></a>
## Get FV Cve Severity Status

- **Endpoint**: `getFirmVulCveSeverityStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulCveSeverityStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvcveseveritystatus

Returns an overview of firmware vulnerabilities grouped by on CVEs (vulnerabilities).
Provides counts for critical, important, moderate, and low severity vulnerabilities, including exploit-specific counts for each level.
The response includes aggregated CVE statistics, display labels, color coding, and supports optional customized views.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulCveSeverityStatus?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomizeDataViewName
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Indicates the specific report type and the page or tab within the application from which the report was generated. | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Color": [
        "#F34848",
        "#FAAD5A",
        "#FFE89E",
        "#AC4CAB"
    ],
    "Label": "Vulnerabilities Count",
    "moderateCveCount": 189,
    "Data": [
        [
            "Critical",
            35
        ],
        [
            "Important",
            192
        ],
        [
            "Moderate",
            189
        ],
        [
            "Low",
            10
        ]
    ],
    "totalCount": 426,
    "exploitModerateCount": 0,
    "exploitImportantCount": 1,
    "importantCveCount": 192,
    "DescriptionName": "Vulnerabilities",
    "exploitCriticalCount": 1,
    "criticalCveCount": 35,
    "lowCveCount": 10,
    "exploitLowCount": 0
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdeviceseveritystatus"></a>
## Get FV Device Severity Status

- **Endpoint**: `getFirmVulDeviceSeverityStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulDeviceSeverityStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdeviceseveritystatus

Returns a summary of firmware vulnerability status, grouped by devices. The response provides counts of devices impacted by each severity category (critical, important, moderate, low), as well as exploit-specific device counts and additional metadata.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDeviceSeverityStatus?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Indicates the specific report type and the page or tab within the application from which the report was generated. | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Color": [
        "#F34848",
        "#FAAD5A",
        "#FFE89E",
        "#AC4CAB"
    ],
    "Label": "Vulnerable Devices Count",
    "moderateCveCount": 0,
    "Data": [
        [
            "Critical",
            3
        ],
        [
            "Important",
            0
        ],
        [
            "Moderate",
            0
        ],
        [
            "Low",
            0
        ]
    ],
    "totalCount": 760,
    "exploitModerateCount": 0,
    "exploitImportantCount": 0,
    "importantCveCount": 0,
    "DescriptionName": "Devices",
    "exploitCriticalCount": 2,
    "criticalCveCount": 3,
    "lowCveCount": 0,
    "exploitLowCount": 0
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvversionseveritystatus"></a>
## Get FV Version Severity Status

- **Endpoint**: `getFirmVulVersionSeverityStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulVersionSeverityStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversionseveritystatus

Returns a summary of vulnerable firmware information grouped by OS version. The response provides counts of vulnerable firmware versions affected by each severity category (critical, important, moderate, low), exploit-specific version counts, color coding, and additional metadata.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulVersionSeverityStatus?apiKey=********&DG_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Indicates the specific report type and the page or tab within the application from which the report was generated. | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Color": [
        "#F34848",
        "#FAAD5A",
        "#FFE89E",
        "#AC4CAB"
    ],
    "Label": "Vulnerable Firmware Versions Count",
    "moderateCveCount": 0,
    "Data": [
        [
            "Critical",
            3,
            "#F34848"
        ],
        [
            "Important",
            0,
            "#FAAD5A"
        ],
        [
            "Moderate",
            0,
            "#FFE89E"
        ],
        [
            "Low",
            0,
            "#AC4CAB"
        ]
    ],
    "totalCount": 1,
    "exploitModerateCount": 0,
    "exploitImportantCount": 0,
    "importantCveCount": 0,
    "DescriptionName": "Firmware Versions",
    "exploitCriticalCount": 2,
    "criticalCveCount": 3,
    "lowCveCount": 0,
    "exploitLowCount": 0
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdashdatacount"></a>
## Get FV Dash Data Count

- **Endpoint**: `getFirmVulDashDataCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulDashDataCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdashdatacount

Returns summary counts for the firmware vulnerability dashboard, including:
- Total number of affected devices
- Total number of exploitable vulnerabilities
- Total number of known vulnerabilities

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDashDataCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"deviceCount":3,"exploitCount":2,"vulerabilityCount":426}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvhvdevicedashtable"></a>
## Get FV HV Device Dash Table

- **Endpoint**: `getFirmVulHighVulDeviceDashTable`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulHighVulDeviceDashTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvhvdevicedashtable

Returns a list of devices identified with the highest counts of firmware vulnerabilities.
For each device, the response includes its ID, hostname or IP, vendor, firmware version, and total vulnerability count.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulHighVulDeviceDashTable?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulDeviceDashGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: No, Search: No
- Column Value: NCMVendor__VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: No, Search: No
- Column Value: NCMResource__OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "cell": [
                2,
                "10.5.X.X",
                "Fortinet",
                "[NA]",
                334
            ]
        },
        {
            "cell": [
                4,
                "10.5.X.X",
                "Juniper",
                "[NA]",
                334
            ]
        },
        {
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                "Cisco",
                "15.4(3)M5",
                92
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdiscoverdashwidgetcount"></a>
## Get FV Discover Dash Wid Get Count

- **Endpoint**: `getFirmVulDiscoverDashWidgetCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdiscoverdashwidgetcount

Returns the count of newly discovered firmware vulnerabilities for a specified time duration. The response enables tracking how many vulnerabilities were identified within the given period.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount?apiKey=********&TIME_DURATION=1701043200,1701133200
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days" or start time(in epoch) , end time (in epoch) | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"VulCount":0}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="requestfvdataupdate"></a>
## Request FV Data Update

- **Endpoint**: `requestFirmVulDataUpdate`
- **Method**: `POST`
- **Path**: `/api/json/ncmcompliance/requestFirmVulDataUpdate`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#requestfvdataupdate

Allows users to request an update of vulnerability data for a particular vendor, OS type, and OS version that is not currently listed in Network Configuration Manager.The devices' OS information list will be sent to the Network Configuration Manager support team.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/requestFirmVulDataUpdate?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"msg":"Vulnerability Data Requested Successfully","isSuccess":true}
```

> Rate limit: 12 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvexposeddeviceslist"></a>
## Get FV Exposed Devices List

- **Endpoint**: `getFirmVulnExposedDevicesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnExposedDevicesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddeviceslist

Returns a list of exposed devices based on firmware vulnerability, optionally filtered by severity, exploit presence, and device group. The response includes details per device such as host name, vendor, OS version, device series, model, and vulnerability count.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnExposedDevicesList?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulnExposedDevicesList<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: NCMResource__RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: No, Search: No
- Column Value: NCMVendor__VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "26",
    "rows": [
        {
            "cell": [
                23701,
                "10.15.20.25",
                "Fortinet",
                "v4.0",
                "[NA]",
                "51B",
                1
            ]
        },
        {
            "cell": [
                39304,
                "10.15.20.25",
                "Fortinet",
                "v7.2.6",
                "[NA]",
                "[NA]",
                153
            ]
        },
        {
            "cell": [
                62101,
                "12.A.B.C",
                "F5",
                "17.1.3-0.20.11",
                "[NA]",
                "[NA]",
                5
            ]
        },
        {
            "cell": [
                61803,
                "12.M.N.O",
                "Nokia",
                "22.9.R2",
                "[NA]",
                "[NA]",
                2
            ]
        },
        {
            "cell": [
                61202,
                "12.23.23.23",
                "F5",
                "17.5.1",
                "[NA]",
                "[NA]",
                38
            ]
        },
        {
... (截斷，完整共 292 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvexposeddevicevul"></a>
## Get FV Exposed Device Vul

- **Endpoint**: `getFirmVulExposedDeviceVul`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulExposedDeviceVul`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddevicevul

Returns a list of firmware vulnerabilities for a specific exposed device based on resourceid, optionally filtered by severity, exploit status, and device group.
The response includes details for each CVE such as CVE ID, base score, vulnerability type, severity, exploit status, and patch availability.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulExposedDeviceVul?apiKey=********&rsId=602&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| rsId | Resource id of the device | long | - | No |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_FirmVulDeviceReportGrid_Sub_Grid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = CVEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = CVEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"CVEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: CVEID, Column Index: CVEID, Sortable: Yes, Search: Yes
- Column Value: BASESCORE, Column Index: BASESCORE, Sortable: Yes, Search: Yes
- Column Value: SEVERITY, Column Index: SEVERITY, Sortable: Yes, Search: Yes
- Column Value: VULTYPE, Column Index: VULTYPE, Sortable: Yes, Search: Yes
- Column Value: EXPLOIT, Column Index: EXPLOIT, Sortable: Yes, Search: Yes
- Column Value: PATCH, Column Index: PATCH, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "BASESCORE": 8.8,
            "CVEID": "CVE-2025-0108",
            "EXPLOIT": false,
            "VULTYPE": [
                "Execute Code"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "BASESCORE": 8.4,
            "CVEID": "CVE-2025-4230",
            "EXPLOIT": false,
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "BASESCORE": 8.2,
            "CVEID": "CVE-2025-0130",
            "EXPLOIT": false,
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "BASESCORE": 7.1,
            "CVEID": "CVE-2025-0111",
            "EXPLOIT": false,
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "BASESCORE": 6.9,
            "CVEID": "CVE-2025-0109",
            "EXPLOIT": false,
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 2,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "BASESCORE": 6.9,
            "CVEID": "CVE-2025-4615",
            "EXPLOIT": false,
            "SEVERITY": 2,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
... (截斷，完整共 138 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvversionsubtable"></a>
## Get FV Version Sub Table

- **Endpoint**: `getFirmVulVersionSubTable`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulVersionSubTable`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversionsubtable

Returns a list of firmware vulnerabilities and affected device details based on a specified OS version and vendor, with optional filters for severity, exploit status, and device group. The response includes vendor, OS version, device information, CVE details, base score, vulnerability type, severity, exploit status, and patch information.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulVersionSubTable?apiKey=********&osVer=17.1.3-0.20.11&vendor=F5&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| osVer | OS Version of the device | String | - | No |
| vendor | Device Vendor Name | String | - | No |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | String | - | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_FirmVulVersionDashGrid_Sub_Grid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: HOSTNAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: IPADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: Yes
- Column Value: CVEID, Column Index: CVEID, Sortable: Yes, Search: Yes
- Column Value: BASESCORE, Column Index: BASESCORE, Sortable: Yes, Search: Yes
- Column Value: SEVERITY, Column Index: SEVERITY, Sortable: Yes, Search: Yes
- Column Value: VULTYPE, Column Index: VULTYPE, Sortable: Yes, Search: Yes
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: PATCH, Column Index: PATCH, Sortable: No, Search: No
- Column Value: PROBENAME, Column Index: ProbeName, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "resourceID": 48905,
            "SERIES": "[NA]",
            "BASESCORE": 8.1,
            "HOSTNAME": "172.1.1.1",
            "CVEID": "CVE-2024-6387",
            "EXPLOIT": false,
            "IPADDRESS": "172.1.1.1",
            "MODEL": "DCS-7050SX3-48C8-F",
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "resourceID": 48905,
            "SERIES": "[NA]",
            "BASESCORE": 7.5,
            "HOSTNAME": "172.1.1.1",
            "CVEID": "CVE-2025-6188",
            "EXPLOIT": false,
            "IPADDRESS": "172.1.1.1",
            "MODEL": "DCS-7050SX3-48C8-F",
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 3,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "resourceID": 48905,
            "SERIES": "[NA]",
            "BASESCORE": 6.5,
            "HOSTNAME": "172.1.1.1",
            "CVEID": "CVE-2024-5872",
            "EXPLOIT": false,
            "IPADDRESS": "172.1.1.1",
            "MODEL": "DCS-7050SX3-48C8-F",
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 2,
            "PATCH": "Patch finding not supported for this vendor"
        },
        {
            "resourceID": 48905,
            "SERIES": "[NA]",
            "BASESCORE": 4.3,
            "HOSTNAME": "172.1.1.1",
            "CVEID": "CVE-2024-7095",
            "EXPLOIT": false,
            "IPADDRESS": "172.1.1.1",
            "MODEL": "DCS-7050SX3-48C8-F",
            "VULTYPE": [
                "Not Defined"
            ],
            "SEVERITY": 2,
... (截斷，完整共 79 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvexposeddevicedashcount"></a>
## Get FV Exposed Device Dash Count

- **Endpoint**: `getFirmVulnExposedDeviceDashCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnExposedDeviceDashCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddevicedashcount

Returns counts and grouping information based on exposed devices with firmware vulnerabilities. The response includes the total number of exposed devices, number of exploitable devices along with device group-based metadata .

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnExposedDeviceDashCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "LoginId": 24307,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
        },
        {
            "value": "Backup Failure _Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Branch Devices ",
            "key": "15903",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "14102",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "14101",
            "selected": false
        },
        {
            "value": "Cisco Test ",
            "key": "9301",
            "selected": false
        },
        {
            "value": "CiscoGroup",
            "key": "4201",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        },
        {
            "value": "CiscoSwitch Group",
            "key": "3",
            "selected": false
        },
        {
            "value": "Compliance Group",
            "key": "13501",
            "selected": false
        },
        {
            "value": "Core Devices",
            "key": "15904",
            "selected": false
        },
        {
... (截斷，完整共 336 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvversiondistdashcount"></a>
## Get FV Version Dist Dash Count

- **Endpoint**: `getFirmVulnVersionDistDashCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnVersionDistDashCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversiondistdashcount

Returns counts and grouping information for firmware vulnerabilities distributed by OS version. The response includes the total number of vulnerabilities, affected devices, and exploitable vulnerabilities, along with device group metadata.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnVersionDistDashCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "vulCount": 1217,
    "LoginId": 24307,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
        },
        {
            "value": "Backup Failure _Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Branch Devices ",
            "key": "15903",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "14102",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "14101",
            "selected": false
        },
        {
            "value": "Cisco Test ",
            "key": "9301",
            "selected": false
        },
        {
            "value": "CiscoGroup",
            "key": "4201",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        },
        {
            "value": "CiscoSwitch Group",
            "key": "3",
            "selected": false
        },
        {
            "value": "Compliance Group",
            "key": "13501",
            "selected": false
        },
        {
            "value": "Core Devices",
            "key": "15904",
            "selected": false
        },
... (截斷，完整共 336 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdevicewithpatchescount"></a>
## Get FV Device With Patches Count

- **Endpoint**: `getFirmVulnDevicesWithPatchesCount`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicewithpatchescount

Returns counts and group information for devices with available patches for firmware vulnerabilities. The response includes the total number of devices with patches, counts of high vulnerability devices with patches, total vulnerabilities with patches, and device group metadata for further analysis.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "deviceCountWithPatches": 10,
    "IsDeviceGroupSelected": false,
    "LoginId": 24307,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
        },
        {
            "value": "Backup Failure _Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Branch Devices ",
            "key": "15903",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "14102",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "14101",
            "selected": false
        },
        {
            "value": "Cisco Test ",
            "key": "9301",
            "selected": false
        },
        {
            "value": "CiscoGroup",
            "key": "4201",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        },
        {
            "value": "CiscoSwitch Group",
            "key": "3",
            "selected": false
        },
        {
            "value": "Compliance Group",
            "key": "13501",
            "selected": false
        },
        {
            "value": "Core Devices",
            "key": "15904",
            "selected": false
        },
... (截斷，完整共 337 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvpatcheslist"></a>
## Get FV Patches List

- **Endpoint**: `getFirmVulnPatchesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnPatchesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvpatcheslist

Returns a list of devices with available firmware patches addressing vulnerabilities.
The response includes device details (hostname/IP, vendor), OS version, count of vulnerabilities, number of patches available, and latest patch version for each device.
Devices can be filtered by severity, exploit status, and device group as optional parameters.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnPatchesList?apiKey=********&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulnPatchesGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: No, Search: No
- Column Value: VENDORNAME, Column Index: NCMVendor__VENDORNAME, Sortable: Yes, Search: Yes
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "10",
    "rows": [
        {
            "PATCHES_COUNT": 6,
            "OSVERSION": "KB.16.11.0002",
            "VULN_COUNT": 6,
            "RESOURCENAME": "172.1.1.1",
            "rsId": 45001,
            "LATEST_PATCH": "YC.16.11.0016",
            "id": 45001,
            "VENDORNAME": "HP"
        },
        {
            "PATCHES_COUNT": 6,
            "OSVERSION": "KB.16.11.0002",
            "VULN_COUNT": 6,
            "RESOURCENAME": "172.1.1.1",
            "rsId": 25201,
            "LATEST_PATCH": "NA",
            "id": 25201,
            "VENDORNAME": "HP"
        },
        {
            "PATCHES_COUNT": 5,
            "OSVERSION": "8.10.0.11",
            "VULN_COUNT": 5,
            "RESOURCENAME": "192.1.1.1",
            "rsId": 60304,
            "LATEST_PATCH": "YC.16.11.0016",
            "id": 60304,
            "VENDORNAME": "Aruba"
        },
        {
            "PATCHES_COUNT": 421,
            "OSVERSION": "15.1R5.5",
            "VULN_COUNT": 421,
            "RESOURCENAME": "192.1.1.1",
            "rsId": 54903,
            "LATEST_PATCH": "24.2R2",
            "id": 54903,
            "VENDORNAME": "Juniper"
        },
        {
            "PATCHES_COUNT": 118,
            "OSVERSION": "15.1(3)T1",
            "VULN_COUNT": 118,
            "RESOURCENAME": "192.1.1.1",
            "rsId": 9006,
            "LATEST_PATCH": "15.9(3)M11",
            "id": 9006,
            "VENDORNAME": "Cisco"
        },
        {
            "PATCHES_COUNT": 82,
            "OSVERSION": "15.4(3)M5",
            "VULN_COUNT": 82,
            "RESOURCENAME": "192.1.1.1",
            "rsId": 901,
... (截斷，完整共 106 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvdevicepatches"></a>
## Get FV Device Patches

- **Endpoint**: `getFirmVulnDevicePatches`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getFirmVulnDevicePatches`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicepatches

Returns a list of firmware vulnerabilities with patch details for a specific device.
The response provides CVE identifiers, base scores, exploit status, vulnerability types, vendor, product, severity rating, patch ID, and patch version for each vulnerability affecting the device.
Optional filters include severity, exploit status, and device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnDevicePatches?apiKey=********&rsId=45001&SEVERITY=critical,important
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| rsId | Resource id of the device | long | - | yes |
| SEVERITY | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Filters vulnerabilities by exploit available (`true` or `false`). | boolean | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulnPatchesSubGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMFVVULNERABILITYDETAILS__CVEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMFVVULNERABILITYDETAILS__CVEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMFVVULNERABILITYDETAILS__CVEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: CVEID, Column Index: NCMFVVULNERABILITYDETAILS__CVEID, Sortable: No, Search: Yes
- Column Value: BASESCORE2, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: Yes, Search: Yes
- Column Value: VULNTYPE, Column Index: NCMCVETypeDetails__TYPENAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "product": "ArubaOS-S Switch",
            "CVEID": "CVE-2023-39268",
            "vendor": "HP",
            "BASESCORE2": 9.8,
            "EXPLOIT": false,
            "rsId": 45001,
            "VULTYPE": [
                "Memory corruption"
            ],
            "SEVERITY": 4,
            "PATCH_ID": 1208114,
            "PATCH": "KB.16.11.0007"
        },
        {
            "product": "ArubaOS-S Switch",
            "CVEID": "CVE-2022-23676",
            "vendor": "HP",
            "BASESCORE2": 9.3,
            "EXPLOIT": false,
            "rsId": 45001,
            "VULTYPE": [
                "Overflow"
            ],
            "SEVERITY": 4,
            "PATCH_ID": 1196680,
            "PATCH": "KB.16.11.0004"
        },
        {
            "product": "ArubaOS-S Switch",
            "CVEID": "CVE-2022-23677",
            "vendor": "HP",
            "BASESCORE2": 9.3,
            "EXPLOIT": false,
            "rsId": 45001,
            "VULTYPE": [
                "Cross Site Scripting"
            ],
            "SEVERITY": 3,
            "PATCH_ID": 1196712,
            "PATCH": "KB.16.11.0004"
        },
        {
            "product": "ArubaOS-S Switch",
            "CVEID": "CVE-2023-39267",
            "vendor": "HP",
            "BASESCORE2": 6.5,
            "EXPLOIT": false,
            "rsId": 45001,
            "VULTYPE": [
                "Execute Code"
            ],
            "SEVERITY": 2,
            "PATCH_ID": 1208082,
            "PATCH": "KB.16.11.0013"
        },
        {
            "product": "ArubaOS-S Switch",
... (截斷，完整共 88 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getpatchtreedetails"></a>
## Get Patch Tree Details

- **Endpoint**: `getPatchTreeDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getPatchTreeDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpatchtreedetails

Returns details of vulnerabilities and corresponding available patches for a device firmware version, including patch tree relationships by resource, patch, vendor, and OS type.
For a given device/version, the response lists each vulnerability (CVE), the recommended patch version, associated vulnerability count, and severity, as well as summary information such as current device version and latest available patch.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getPatchTreeDetails?apiKey=********&id=45001&idType=resourceId&vendor=aruba&osType=arubaos-s switch
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| rsId | Resource id of the device | long | - | No |
| id | Device Id | long | - | yes |
| idType | Must be either `resourceId` or `patchId` | - | ^(resourceId\|patchId)$ | yes |
| vendor | Device Vendor Name | - | ^([p{L}p{N}+_s()-])+$ | No |
| osType | Device OS Type | - | ^([p{L}p{N}P{InBasicLatin}.,/s-_[]()])+$ | No |
| patchVersion | Remediation of vulnerability | - | ^([p{L}p{N}P{InBasicLatin}.,:s-_()[]])+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "product": "arubaos",
    "HOSTNAME": "172.1.1.1",
    "vendor": "aruba",
    "patches": {
        "45001": [
            {
                "VULN_COUNT": 4,
                "CVEID": "CVE-2022-23676",
                "patchVersion": "KB.16.11.0004",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1196680,
                "SEVERITY": 4
            },
            {
                "VULN_COUNT": 2,
                "CVEID": "CVE-2023-39268",
                "patchVersion": "KB.16.11.0007",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208114,
                "SEVERITY": 4
            },
            {
                "VULN_COUNT": 4,
                "CVEID": "CVE-2022-23677",
                "patchVersion": "KB.16.11.0004",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1196712,
                "SEVERITY": 3
            },
            {
                "VULN_COUNT": 3,
                "CVEID": "CVE-2023-39266",
                "patchVersion": "KB.16.11.0006",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208050,
                "SEVERITY": 2
            },
            {
                "VULN_COUNT": 1,
                "CVEID": "CVE-2023-39267",
                "patchVersion": "KB.16.11.0013",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208082,
                "SEVERITY": 2
            },
            {
                "VULN_COUNT": 0,
                "CVEID": "CVE-2024-26303",
                "patchVersion": "KB.16.11.0016",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1212540,
                "SEVERITY": 2
            }
... (截斷，完整共 65 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvlatestpatchdetails"></a>
## Get FV Latest Patch Details

- **Endpoint**: `getVulnLatestPatchDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getVulnLatestPatchDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlatestpatchdetails

Returns details of the latest available firmware vulnerability patch for a specified device.
The response provides the hostname, vendor, OS type, current OS version, and the latest patch version available for the device.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getVulnLatestPatchDetails?apiKey=********&rsId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| rsId | Resource id of the device | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "HOSTNAME": "172.1.1.1",
    "vendor": "aruba",
    "osType": "arubaos",
    "LATEST_PATCH": "YC.16.11.0016",
    "osversion": "kb.16.11.2",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getfvpatchcvedetails"></a>
## Get FV Patch Cve Details

- **Endpoint**: `getVulnPatchCveDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcompliance/getVulnPatchCveDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvpatchcvedetails

Retrieves the list of vulnerabilities (CVEs) with its details like cveid, summary, basescore that would exist after applying the latest available firmware patch.

**範例 URL**

```
http://localhost:8060/api/json/ncmcompliance/getVulnPatchCveDetails?apiKey=********&vendor=Cisco&osType=IOS%20XE%20Software&osversion=15.9(3)M11
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| vendor | Device Vendor Name | - | ^([p{L}p{N}+_s()-])+$ | yes |
| osType | Device OS Type | - | ^([p{L}p{N}P{InBasicLatin}.,s-_[]])+$ | yes |
| osversion |  | - | ^([p{L}p{N}P{InBasicLatin}.,:s-_()[]])+$ | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FirmVulnPatchCveDetailsGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMFVVULNERABILITYDETAILS__CVEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMFVVULNERABILITYDETAILS__CVEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMFVVULNERABILITYDETAILS__CVEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: CVEID, Column Index: NCMFVVULNERABILITYDETAILS__CVEID, Sortable: No, Search: Yes
- Column Value: BASESCORE2, Column Index: NCMFVVULNERABILITYDETAILS__BASESCORE2, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "-1",
    "rows": [
        {
            "SUMMARY": "Cisco Secure Firewall Adaptive Security Appliance Software, Secure Firewall Threat Defense Software, IOS Software, IOS XE Software, and IOS XR Software Web Services Remote Code Execution Vulnerability",
            "CVEID": "CVE-2025-20363",
            "BASESCORE2": 9,
            "SEVERITY": 4
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20224",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20225",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20239",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20252",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20254",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
            "CVEID": "CVE-2025-20253",
            "BASESCORE2": 8.6,
            "VULTYPE": "Denial Of Service",
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS and IOS XE Software TACACS+ Authentication Bypass Vulnerability",
            "CVEID": "CVE-2025-20160",
            "BASESCORE2": 8.1,
            "SEVERITY": 3
        },
        {
            "SUMMARY": "Cisco IOS and IOS XE Software SNMP Denial of Service and Remote Code Execution Vulnerability",
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
