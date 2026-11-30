# NCM REST API — Reports

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html （141 個 API）

## 目錄

- [Request To Update EOL Data](#requesttoupdateeoldata) — `POST /api/json/ncmreports/requestToUpdateEOLEOSData`
- [Firmware Vulnerabilities CSV XLSX Report](#firmwarevulnerabilitiescsvxlsxreport) — `GET /api/json/ncmreports/exportFVReport`
- [Firmware Vulnerabilities Exposed Devices CSV XLSX Report](#firmwarevulnerabilitiesexposeddevicescsvxlsxreport) — `GET /api/json/ncmreports/exportFVReport`
- [Firmware Vulnerabilities CVE CSV XLSX Report](#firmwarevulnerabilitiescvecsvxlsxreport) — `GET /api/json/ncmreports/exportFVReport`
- [Firmware Vulnerabilities History CSV XLSX Report](#firmwarevulnerabilitieshistorycsvxlsxreport) — `GET /api/json/ncmreports/exportFVReport`
- [Firmware Vulnerabilities Patches CSV XLSX Report](#firmwarevulnerabilitiespatchescsvxlsxreport) — `GET /api/json/ncmreports/exportFVReport`
- [Firmware Vulnerabilities Fix Trend CSV XLSX Report](#firmwarevulnerabilitiesfixtrendcsvxlsxreport) — `GET /client/api/json/ncmreports/exportFVReport`
- [Hardware Inventory PDF Report](#hardwareinventorypdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [OS Version PDF Report](#osversionpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Model PDF Report](#devicemodelpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Status PDF Report](#devicestatuspdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Management Status PDF Report](#devicemanagementstatuspdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Conflict PDF Report](#conflictpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device EOL PDF Report](#deviceeolpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Compliance PDF Report](#compliancepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerabilities Device PDF Report](#firmwarevulnerabilitiesdevicepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerabilities CVE PDF Report](#firmwarevulnerabilitiescvepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerabilities Version PDF Report](#firmwarevulnerabilitiesversionpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [OS Version History PDF Report](#osversionhistorypdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Credential Profiles PDF Report](#devicecredentialprofilespdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Credentials PDF Report](#devicecredentialspdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [User Access PDF Report](#useraccesspdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Configuration Upload Request PDF Report](#configurationuploadrequestpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [User Audit PDF Report](#userauditpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Configuration Review PDF Report](#configurationreviewpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [BackUp Status PDF Report](#backupstatuspdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Config Changes PDF Reports](#configchangespdfreports) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Config Changes Trend PDF Report](#configchangestrendpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Custom PDF Report](#custompdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Operation Audit PDF Report](#operationauditpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Compliance PDF Report](#devicecompliancepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Policy Compliance PDF Report](#policycompliancepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Config Diff PDF Report](#configdiffpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Custom Template Result PDF Report](#customtemplateresultpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerability and Patch PDF Report](#firmwarevulnerabilityandpatchpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerability Fix Trend PDF Report](#firmwarevulnerabilityfixtrendpdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Firmware Vulnerability Fix Trend CVE PDF Report](#firmwarevulnerabilityfixtrendcvepdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Device Vulnerability History PDF Report](#devicevulnerabilityhistorypdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Discovery PDF Report](#discoverypdfreport) — `GET /api/json/ncmreports/NCMReportPDFGenerator`
- [Hardware Inventory Report Data](#hardwareinventoryreportdata) — `GET /api/json/ncmreports/getNetworkInvReport`
- [Firmware Inventory Pre Render](#firmwareinventoryprerender) — `GET /api/json/ncmreports/getUserAccessReport`
- [Firmware Inventory Report Pre Render](#firmwareinventoryreportprerender) — `GET /api/json/ncmreports/getFirmwareInvPrerender`
- [Configuration Report Pre Render](#configurationreportprerender) — `GET /api/json/ncmreports/getPCIReportPreRender`
- [Firmware Inventory Report Data](#firmwareinventoryreportdata) — `GET /api/json/ncmreports/getFirmwareInvReport`
- [Device Model Inventory Report Pre Render](#devicemodelinventoryreportprerender) — `GET /api/json/ncmreports/getDeviceModelInvPrerender`
- [Device Model Inventory Report Data](#devicemodelinventoryreportdata) — `GET /api/json/ncmreports/getDeviceModelInvReport`
- [Config Changes Report Data](#configchangesreportdata) — `GET /api/json/ncmreports/getConfigChangesReport`
- [Config Changes Status Data](#configchangesstatusdata) — `GET /api/json/ncmreports/getconfigChangesStatus`
- [Device Status Report Data](#devicestatusreportdata) — `GET /api/json/ncmreports/getDeviceStatusReport`
- [Device MGMT Status Report Data](#devicemgmtstatusreportdata) — `GET /api/json/ncmreports/getDeviceMgmtStatusReport`
- [Device Audit Report Pre Render](#deviceauditreportprerender) — `GET /api/json/ncmreports/getDeviceAuditPrerender`
- [Device Audit Report Data](#deviceauditreportdata) — `GET /api/json/ncmreports/getDeviceAuditReport`
- [Device Status Report Pre Render](#devicestatusreportprerender) — `GET /api/json/ncmreports/getDevStatusPrerender`
- [Device MGMT Status Report Pre Render](#devicemgmtstatusreportprerender) — `GET /api/json/ncmreports/getDevMgmtStatusPrerender`
- [Config Change Trend Report Data](#configchangetrendreportdata) — `GET /api/json/ncmreports/getConfigChangeTrendReport`
- [Change Trend Report Data](#changetrendreportdata) — `GET /api/json/ncmreports/getChangeTrendReport`
- [Firmware Inventory Inner Data](#firmwareinventoryinnerdata) — `GET /api/json/ncmreports/getFirmwareInvInnerData`
- [Device Inventory inner Data](#deviceinventoryinnerdata) — `GET /api/json/ncmreports/getDeviceInvInnerData`
- [Device Response](#deviceresponse) — `GET /api/json/ncmreports/getDevResponse`
- [User Audit Report Data](#userauditreportdata) — `GET /api/json/ncmreports/getUserAuditReport`
- [StartUp Running Conflict Report Pre Render](#startuprunningconflictreportprerender) — `GET /api/json/ncmreports/getStarupRunningConflictPreRender`
- [Config Change Report Pre Render](#configchangereportprerender) — `GET /api/json/ncmreports/getConfigChangeReportPreRender`
- [Config Change Trend Report Pre Render](#configchangetrendreportprerender) — `GET /api/json/ncmreports/getConfigChangeTrendReportPreRender`
- [EOL EOS Report Pre Render](#eoleosreportprerender) — `GET /api/json/ncmreports/getEOLEOSReportPreRender`
- [Compliance Report Pre Render](#compliancereportprerender) — `GET /api/json/ncmreports/getComplianceReportPreRender`
- [User Access Report Pre Render](#useraccessreportprerender) — `GET /api/json/ncmreports/getUserAccessReportPreRender`
- [Config Upload Req Report Pre Render](#configuploadreqreportprerender) — `GET /api/json/ncmreports/getConfigUploadReqReportPreRender`
- [User Audit Report Pre Render](#userauditreportprerender) — `GET /api/json/ncmreports/getUserAuditReportPreRender`
- [Send Report Mail](#sendreportmail) — `POST /api/json/ncmreports/sendReportMail`
- [Update EOL](#updateeol) — `POST /api/json/ncmreports/updateEOL`
- [Config Change Inner Data](#configchangeinnerdata) — `GET /api/json/ncmreports/exeConfigChangeInnerData`
- [Firmware Vulnerability CVE Pre Render](#firmwarevulnerabilitycveprerender) — `GET /api/json/ncmreports/getFirmwareVulnerabilityCVERender`
- [Firmware Vulnerability Device Report Pre Render](#firmwarevulnerabilitydevicereportprerender) — `GET /api/json/ncmreports/getFirmwareVulDeviceReportRender`
- [Firmware Vulnerability CVE Report Pre Render](#firmwarevulnerabilitycvereportprerender) — `GET /api/json/ncmreports/getFirmwareVulCVEReportRender`
- [Firmware Vulnerability Version Report Pre Render](#firmwarevulnerabilityversionreportprerender) — `GET /api/json/ncmreports/getFirmwareVulVersionReportRender`
- [Firmware Vulnerability Patch Report Pre Render](#firmwarevulnerabilitypatchreportprerender) — `GET /api/json/ncmreports/getFirmVulnPatchReportRender`
- [BackUp Status Report Data](#backupstatusreportdata) — `GET /api/json/ncmreports/getBackupStatusReport`
- [BackUp Status Report Pre Render](#backupstatusreportprerender) — `GET /api/json/ncmreports/getBackupStatusReportRenderer`
- [FV Fix Trend Report Pre Render](#fvfixtrendreportprerender) — `GET /api/json/ncmreports/getFvFixTrendReportPreRender`
- [FV Fix Trend CVE Report Pre Render](#fvfixtrendcvereportprerender) — `GET /api/json/ncmreports/getFvFixTrendCveReportPreRender`
- [FV Device Vuln History Report Pre Render](#fvdevicevulnhistoryreportprerender) — `GET /api/json/ncmreports/getFvDeviceVulnHistoryReportPreRender`
- [OS version History Report Pre Render](#osversionhistoryreportprerender) — `GET /api/json/ncmreports/getOsVersionHistoryReportPreRender`
- [Device Credential Profiles Report Pre Render](#devicecredentialprofilesreportprerender) — `GET /api/json/ncmreports/getDeviceCredentialProfilesReportPreRender`
- [Device Credentials Report Pre Render](#devicecredentialsreportprerender) — `GET /api/json/ncmreports/getDeviceCredentialsReportPreRender`
- [FV Daily Trend Data](#fvdailytrenddata) — `GET /api/json/ncmreports/getFVDailyTrendData`
- [FV Daily Trend CVE Data](#fvdailytrendcvedata) — `GET /api/json/ncmreports/getFVDailyTrendDataSubGrid`
- [FV Daily Trend Graph Data](#fvdailytrendgraphdata) — `GET /api/json/ncmreports/getFVDailyTrendGraphData`
- [Device Vuln History Data](#devicevulnhistorydata) — `GET /api/json/ncmreports/getDeviceVulnHistory`
- [Vuln Devices List Data](#vulndeviceslistdata) — `GET /api/json/ncmreports/getVulnDevicesList`
- [OS version List Data](#osversionlistdata) — `GET /api/json/ncmreports/getOsVersionsList`
- [OS Version History Data](#osversionhistorydata) — `GET /api/json/ncmreports/getOsVersionHistory`
- [Device Credential Profiles Data](#devicecredentialprofilesdata) — `GET /api/json/ncmreports/getDeviceCredentialProfiles`
- [Device Credentials Data](#devicecredentialsdata) — `GET /api/json/ncmreports/getDeviceCredentials`
- [Devices And Columns Of Device Type](#devicesandcolumnsofdevicetype) — `GET /api/json/ncmreports/getDevicesAndColumnsOfDevType`
- [Add Advance Report](#addadvancereport) — `POST /api/json/ncmreports/addAdvReport`
- [Edit Advance Report](#editadvancereport) — `POST /api/json/ncmreports/editAdvReport`
- [Delete Advance Report](#deleteadvancereport) — `POST /api/json/ncmreports/deleteAdvReport`
- [Get Advance Report Details](#getadvancereportdetails) — `GET /api/json/ncmreports/getAdvReportDetails`
- [Get Advance Report List](#getadvancereportlist) — `GET /api/json/ncmreports/getAdvReportList`
- [Export Advance Report](#exportadvancereport) — `GET /api/json/ncmreports/exportAdvReport`
- [Get Advance Report Meta](#getadvancereportmeta) — `GET /api/json/ncmreports/getAdvReportMeta`
- [Load Advance Report](#loadadvancereport) — `GET /api/json/ncmreports/loadAdvReport`
- [Add New Custom Report](#addnewcustomreport) — `POST /api/json/ncmreports/addNewCustomReport`
- [Edit Custom Report](#editcustomreport) — `POST /api/json/ncmreports/editCustomReport`
- [Update Custom Report](#updatecustomreport) — `POST /api/json/ncmreports/updateCustomReport`
- [Show Custom Report Details](#showcustomreportdetails) — `GET /api/json/ncmreports/showCustomReportDetails`
- [List Of Custom Report](#listofcustomreport) — `GET /api/json/ncmreports/getListOfCustomReports`
- [Custom Report Column Name and Model](#customreportcolumnnameandmodel) — `GET /api/json/ncmreports/getCustomReportColNameandModels`
- [Hardware Inventory CSV Report](#hardwareinventorycsvreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [OS Version CSV XLSX Report](#osversioncsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device Model CSV XLSX Report](#devicemodelcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device Management Status CSV XLSX Report](#devicemanagementstatuscsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device Status CSV XLSX Report](#devicestatuscsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Operation Audit CSV XLSX Report](#operationauditcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Conflict CSV XLSX Report](#conflictcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Configuration Change Annotation CSV XLSX Report](#configurationchangeannotationcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device EOL CSV XLSX Report](#deviceeolcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Compliance CSV XLSX Report](#compliancecsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [User Access CSV XLSX Report](#useraccesscsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [User Audit CSV XLSX Report](#userauditcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Configuration Review CSV XLSX Report](#configurationreviewcsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [OS Version History CSV XLSX Report](#osversionhistorycsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device Credential Profiles CSV XLSX Report](#devicecredentialprofilescsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Device Credentials CSV XLSX Report](#devicecredentialscsvxlsxreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [BackUp Status CSV Report](#backupstatuscsvreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Custom CSV Report](#customcsvreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Custom Template Result CSV Report](#customtemplateresultcsvreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Discovery CSV Report](#discoverycsvreport) — `GET /api/json/ncmreports/NCMReportCSVGenerator`
- [Show Compliance Custom Details](#showcompliancecustomdetails) — `GET /api/json/ncmreports/showComplianceCustomReportsDetails`
- [Hardware Inventory XLSX Report](#hardwareinventoryxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [OS Version XLSX Report](#osversionxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [Device Credential Profiles XLSX Report](#devicecredentialprofilesxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [Device Credentials XLSX Report](#devicecredentialsxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [Custom XLSX Report](#customxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [BackUp Status XLSX Report](#backupstatusxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [Custom Template Result XLSX Report](#customtemplateresultxlsxreport) — `GET /api/json/ncmreports/NCMReportXLSGenerator`
- [CustomTemplate Result Text Report](#customtemplateresulttextreport) — `GET /api/json/ncmreports/NCMReportTextGenerator`
- [Annotation Report Pre Render](#annotationreportprerender) — `GET /api/json/ncmreports/getAnnotationReportPreRender`
- [Delete Custom Report](#deletecustomreport) — `POST /api/json/ncmreports/deleteCustomReport`
- [Get Device Audit Filter Details](#getdeviceauditfilterdetails) — `GET /api/json/ncmreports/getDeviceAuditFilterDetails`
- [Get Backup Health Data](#getbackuphealthdata) — `GET /api/json/ncmreports/getBackupHealthData`

<a id="requesttoupdateeoldata"></a>
## Request To Update EOL Data

- **Endpoint**: `requestToUpdateEOLEOSData`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/requestToUpdateEOLEOSData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#requesttoupdateeoldata

Raises a support ticket to NCM team with a list of Sysoid's and other device details for updating EOL/EOS data

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/requestToUpdateEOLEOSData?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"msg":"Request sent successfully.","isSuccess":true}
```

> Rate limit: 2 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiescsvxlsxreport"></a>
## Firmware Vulnerabilities CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescsvxlsxreport

Exports firmware vulnerability data as CSV or XLSX.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmwareVulnerabilityReport_RTab&export_type=csv
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmwareVulnerabilityReport_RTab)$ | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiesexposeddevicescsvxlsxreport"></a>
## Firmware Vulnerabilities Exposed Devices CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesexposeddevicescsvxlsxreport

Exports data on devices exposed to firmware vulnerabilities as CSV or XLSX.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulDeviceReport_RTab&SEVERITY=critical,important&vulnReportType=ExposedDevices&export_type=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmVulDeviceReport_RTab)$ | No |
| SEVERITY | Comma-separated list of vulnerability severity levels used to filter results. Allowed values: "critical", "important", "moderate", "low", "all". | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| vulReportType | Type of firmware vulnerability report to export. Allowed values: "vuln", "ExposedDevices", "VersionDist". | - | ^(vuln\|ExposedDevices\|VersionDist)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiescvecsvxlsxreport"></a>
## Firmware Vulnerabilities CVE CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescvecsvxlsxreport

Exports firmware CVE report data as CSV or XLSX.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulCveReport_RTab&CVEID=CVE-2024-1234&export_type=csv
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmVulCveReport_RTab)$ | No |
| CVEID | The CVE identifier to filter the report data. | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitieshistorycsvxlsxreport"></a>
## Firmware Vulnerabilities History CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitieshistorycsvxlsxreport

Exports firmware vulnerability history data as CSV or XLSX.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvDeviceVulnHistoryReport_RTab&DG_ID=50&export_type=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FvDeviceVulnHistoryReport_RTab)$ | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiespatchescsvxlsxreport"></a>
## Firmware Vulnerabilities Patches CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiespatchescsvxlsxreport

Exports firmware vulnerability patch data as CSV or XLSX.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvVulnPatchesReport_RTab&DG_ID=17101&export_type=csv&EXPLOIT=false&SEVERITY=all
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FvVulnPatchesReport_RTab)$ | NO |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| SEVERITY | Comma-separated list of vulnerability severity levels used to filter results. Allowed values: "critical", "important", "moderate", "low", "all". | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Indicates whether to filter results by exploit status (true to include only exploited, false otherwise). | boolean | - | No |
| export_type | Format of the exported report file. Allowed values: "csv", "xlsx". | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiesfixtrendcsvxlsxreport"></a>
## Firmware Vulnerabilities Fix Trend CSV XLSX Report

- **Endpoint**: `exportFVReport`
- **Method**: `GET`
- **Path**: `/client/api/json/ncmreports/exportFVReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesfixtrendcsvxlsxreport

Exports trend data for firmware vulnerability fixes as CSV or XLSX.

**範例 URL**

```
https://localhost:8060/client/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendCveReport_RTab&DG_ID=&export_type=csv&TIME_DURATION=last_7_days&CVEID=CVE-2022-22827
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: FvFixTrendReport_RTab, FvFixTrendCveReport_RTab | - | ^(FvFixTrendReport_RTab\|FvFixTrendCveReport_RTab)$ | No |
| export_type | File type for export. Allowed values: "csv", "xlsx" | - | ^(csv\|xlsx)$ | No |
| CVEID | The CVE identifier for the report | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="hardwareinventorypdfreport"></a>
## Hardware Inventory PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventorypdfreport

Generates and exports hardware inventory report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DEVICE_GROUP_ID=1&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(HardwareInventoryReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionpdfreport"></a>
## OS Version PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionpdfreport

Generates and exports OS version report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(OSVersionReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemodelpdfreport"></a>
## Device Model PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelpdfreport

Generates and exports device model report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceModelReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceModelReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicestatuspdfreport"></a>
## Device Status PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatuspdfreport

Generates and exports device status report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceStatusReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceStatusReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemanagementstatuspdfreport"></a>
## Device Management Status PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemanagementstatuspdfreport

Generates and exports device management status report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceManagementStatusReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="conflictpdfreport"></a>
## Conflict PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#conflictpdfreport

Generates and exports configuration conflict report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConflictReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConflictReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceeolpdfreport"></a>
## Device EOL PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceeolpdfreport

Generates and exports device end-of-life status report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceEOLReport_RTab)$ | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="compliancepdfreport"></a>
## Compliance PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancepdfreport

Generates and exports compliance report in PDF format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ComplianceReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ComplianceReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiesdevicepdfreport"></a>
## Firmware Vulnerabilities Device PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesdevicepdfreport

Generates PDF report on devices with firmware vulnerabilities.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulDeviceReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmVulDeviceReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiescvepdfreport"></a>
## Firmware Vulnerabilities CVE PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescvepdfreport

Generates PDF report on firmware vulnerabilities by CVE, supports exposed device reporting.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulCveReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmVulCveReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitiesversionpdfreport"></a>
## Firmware Vulnerabilities Version PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesversionpdfreport

Generates PDF on firmware vulnerability distribution by version.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulVersionReport_RTab&DEVICE_GROUP_ID=&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(FirmVulVersionReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionhistorypdfreport"></a>
## OS Version History PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorypdfreport

Generates PDF of OS version history.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OsVersionHistoryReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(OsVersionHistoryReport_RTab)$ | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialprofilespdfreport"></a>
## Device Credential Profiles PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilespdfreport

Generates PDF of device credential profiles.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialProfilesReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceCredentialProfilesReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialspdfreport"></a>
## Device Credentials PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialspdfreport

Generates PDF of CLI device credentials.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialsReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceCredentialsReport_RTab)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="useraccesspdfreport"></a>
## User Access PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccesspdfreport

Generates PDF report for user and access management.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(UserAccessReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationuploadrequestpdfreport"></a>
## Configuration Upload Request PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationuploadrequestpdfreport

Generates PDF of configuration upload requests.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=UserUploadRequestReport_RTab
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(UserUploadRequestReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="userauditpdfreport"></a>
## User Audit PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditpdfreport

Generates PDF user audit report (access management).

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(UserAuditReportView_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationreviewpdfreport"></a>
## Configuration Review PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreviewpdfreport

Generates PDF for Configuration compliance review.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=PCIReviewReport_RTab
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConfigurationReviewReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatuspdfreport"></a>
## BackUp Status PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuspdfreport

Generates and exports a PDF report for network backup status.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&FILTER_VALUE=SUCCESS,FAILURE
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: BackupStatusReport_RTab | - | ^BackupStatusReport_RTab$ | No |
| FILTER_VALUE | Filter to select specific backup statuses for the report.<br>Allowed values: ALL, SUCCESS, FAILURE, NOTSTARTED | - | ^(ALL\|SUCCESS\|FAILURE\|NOTSTARTED\|SUCCESS,FAILURE\|FAILURE,NOTSTARTED\|SUCCESS,NOTSTARTED)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangespdfreports"></a>
## Config Changes PDF Reports

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangespdfreports

Generates and exports PDF reports for configuration changes report related to device configuration changes within your network.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000&DEVICE_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConfigChangesReport_RTab)$ | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| DEVICE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangestrendpdfreport"></a>
## Config Changes Trend PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangestrendpdfreport

Generates and exports PDF reports for configuration change trend related to device configuration changes within your network.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab&TIME_DURATION=last_7_days
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConfigChangeTrendReport_RTab)$ | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| DEVICE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="custompdfreport"></a>
## Custom PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#custompdfreport

Generates user-defined/custom PDF reports.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomReports_RTab&REPORTID=1001
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID | The unique identifier of the custom report to be generated and exported. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: CustomReports_RTab | - | ^CustomReports_RTab$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="operationauditpdfreport"></a>
## Operation Audit PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#operationauditpdfreport

Generates and exports the Operation Audit Report as a PDF, providing detailed logs and records of operational activities performed on network devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OperationAuditReport_RTab&DEVICE_GROUP_ID=12
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: OperationAuditReport_RTab | - | ^OperationAuditReport_RTab$ | No |
| DG_ID | Device Group ID for which the report is generated. | long | - | No |
| DEVICE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecompliancepdfreport"></a>
## Device Compliance PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecompliancepdfreport

Generates and exports the Device Compliance Report as a PDF, showing compliance status for a specified device against all configured rules.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=Device_ComplianceReport&DEVICE_ID=305&REP_CRI=ALL_RULES
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REP_CRI | Compliance report criteria. Allowed value: ALL_RULES | - | ^(ALL_RULES)$ | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value:Device_ComplianceReport | - | ^Device_ComplianceReport$ | No |
| DEVICE_ID | Resource id of the device | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="policycompliancepdfreport"></a>
## Policy Compliance PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#policycompliancepdfreport

Generates and exports the Policy Compliance Report as a PDF, displaying compliance outcomes against a specified compliance policy.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=Policy_ComplianceReport&COMPPOLICY_ID=2001&REP_CRI=ALL_RULES
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| COMPPOLICY_ID | Policy ID for compliance evaluation. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: Policy_ComplianceReport | - | ^Policy_ComplianceReport$ | No |
| REP_CRI | Report Criteria | - | ^(ALL_RULES)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configdiffpdfreport"></a>
## Config Diff PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configdiffpdfreport

Generates PDF comparing two configuration versions/drafts/baselines.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigDiffView_RTab&DIFF_TYPE=VERSION_VERSION&SHOW_ALL=true&FIRST_VERSION_ID=101&SECOND_VERSION_ID=102
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DIFF_TYPE | Content Diff Type | - | ^(VERSION_VERSION\|VERSION_DRAFT\|DRAFT_VERSION\|DRAFT_DRAFT\|DRAFT_BASELINE)$ | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: ConfigDiffView_RTab | - | ^ConfigDiffView_RTab$ | No |
| SHOW_ALL | Whether to show all lines (true/false). | boolean | - | yes |
| FIRST_VERSION_ID | ID of the first config version or draft. | long | - | yes |
| SECOND_VERSION_ID | ID of the second config version or draft. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customtemplateresultpdfreport"></a>
## Custom Template Result PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultpdfreport

Generates PDF results from configlet/template execution.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=RestApiCustomTemplateResultView&EXECUTION_ID=5002&RESOURCE_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Unique identifier of the configlet execution whose details are to be retrieved. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values : CustomTemplateResultView,RestApiCustomTemplateResultView | - | ^(CustomTemplateResultView\|RestApiCustomTemplateResultView)$ | No |
| RESOURCE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilityandpatchpdfreport"></a>
## Firmware Vulnerability and Patch PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityandpatchpdfreport

Generates PDF on firmware vulnerabilities and patch availability.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmwareVulnerabilityReport_RTab&SEVERITY=critical,important&vulReportType=ExposedDevices
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: FirmwareVulnerabilityReport_RTab,FvVulnPatchesReport_RTab | - | ^(FirmwareVulnerabilityReport_RTab\|FvVulnPatchesReport_RTab)$ | No |
| vulReportType | Type of firmware vulnerability report. Allowed values: vuln, ExposedDevices, VersionDist | - | ^(vuln\|ExposedDevices\|VersionDist)$ | No |
| SEVERITY | Comma-separated list of vulnerability severity levels used to filter results. Allowed values: "critical", "important", "moderate", "low", "all". | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Indicates whether to filter results by exploit status (true to include only exploited, false otherwise). | boolean | - | No |
| fv_search_key | Keyword used to search or filter within firmware vulnerabilities. | - | ^[p{L}p{N}-]+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilityfixtrendpdfreport"></a>
## Firmware Vulnerability Fix Trend PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityfixtrendpdfreport

Generates PDF of firmware vulnerability fix trends over time.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendReport_RTab&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value : FvFixTrendReport_RTab | - | ^FvFixTrendReport_RTab$ | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilityfixtrendcvepdfreport"></a>
## Firmware Vulnerability Fix Trend CVE PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityfixtrendcvepdfreport

Generates PDF on fix trends for specific CVEs in selected time range.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendCveReport_RTab&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value : FvFixTrendCveReport_RTab | - | ^FvFixTrendCveReport_RTab$ | No |
| CVEID | The CVE identifier to filter the report data. | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicevulnerabilityhistorypdfreport"></a>
## Device Vulnerability History PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicevulnerabilityhistorypdfreport

Generates PDF on device vulnerability history, tracking CVE fixes.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvDeviceVulnHistoryReport_RTab&DG_ID=12
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value : FvDeviceVulnHistoryReport_RTab | - | ^FvDeviceVulnHistoryReport_RTab$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="discoverypdfreport"></a>
## Discovery PDF Report

- **Endpoint**: `NCMReportPDFGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportPDFGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#discoverypdfreport

Generates discovery report as a PDF.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DiscoveryReport_RTab&PROFILE_ID=4001
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PROFILE_ID | Specifies the report tab identifier that determines which report type to generate.<br>Example: DiscoveryReport_RTab | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value : DiscoveryReport_RTab | - | ^DiscoveryReport_RTab$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="hardwareinventoryreportdata"></a>
## Hardware Inventory Report Data

- **Endpoint**: `getNetworkInvReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getNetworkInvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventoryreportdata

Retrieves the hardware inventory report for devices in the network. Supports device group filtering, pagination, and optional prerendering for report customization. Returns summary info, device details (including hardware, vendor, OS, interfaces), and links for exporting the data (PDF/CSV).

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getNetworkInvReport?apiKey=********&DG_ID=1&PAGE_NO=1&PAGE_SIZE=10
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PAGE_NO | Page number for pagination. Used in conjunction with `PAGE_SIZE` | int | - | No |
| PAGE_SIZE | Number of records per page for pagination. | int | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| PRERENDERS | If `true`, enables prerendered view for export. | boolean | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "HardwareInventoryReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "START_INDEX": 1,
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DEVICE_GROUP_ID=1&DG_ID=",
... (截斷，完整共 895 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwareinventoryprerender"></a>
## Firmware Inventory Pre Render

- **Endpoint**: `getUserAccessReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getUserAccessReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryprerender

Retrieves a list of users with their access details in the system. This API returns user records—including username, role, and email—for auditing or administration purposes.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getUserAccessReport?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DEUserAccessStatus<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = AaaLogin__LOGIN_ID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = AaaLogin__LOGIN_ID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"AaaLogin__LOGIN_ID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: AaaLogin__LOGIN_ID, Column Index: AaaLogin__LOGIN_ID, Sortable: Yes, Search: Yes
- Column Value: AaaLogin__NAME, Column Index: AaaLogin__NAME, Sortable: Yes, Search: Yes
- Column Value: AaaContactInfo__EMAILID, Column Index: AaaContactInfo__EMAILID, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                "admin",
                "Administrator",
                "saravanababu.s@zohocorp.com"
            ]
        },
        {
            "id": 303,
            "cell": [
                303,
                "chennai_user",
                "Administrator",
                "saravanababu.chennai@zohocorp.com"
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "ncm_user",
                "Administrator",
                "test1@test.com"
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwareinventoryreportprerender"></a>
## Firmware Inventory Report Pre Render

- **Endpoint**: `getFirmwareInvPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareInvPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryreportprerender

Retrieves a pre-rendered firmware (OS version) inventory report for all devices, optionally filtered by device group. Returns device group information, report export URLs, and metadata to support PDF export or display in dashboards.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareInvPrerender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "OSVersionReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationreportprerender"></a>
## Configuration Report Pre Render

- **Endpoint**: `getPCIReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getPCIReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreportprerender

Retrieves metadata for the Configuration Review compliance report, including export URLs and report configuration information. Optionally accepts a device group filter for context.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getPCIReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/NCMConfigurationReviewReportView.pdf",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigurationReviewReport_RTab",
    "EXPORT_CSV_URL": "/viewpdf/NCMConfigurationReviewReportView.pdf",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ConfigurationReviewReport_RTab",
    "TITLE": "Configuration Review Report",
    "REPORT_TIME": "Nov 15, 2025 03:41 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwareinventoryreportdata"></a>
## Firmware Inventory Report Data

- **Endpoint**: `getFirmwareInvReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareInvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryreportdata

Retrieves a firmware (OS version) inventory summary for devices in the network, optionally grouped or filtered by device group or customized view.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareInvReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DG_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate | String | - | No |
| DG_ID | Device Group ID for filtering devices by group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_FirmwareInventory<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: id, Column Index: id, Sortable: No, Search: No
- Column Value: devicetypeParam, Column Index: devicetypeParam, Sortable: No, Search: No
- Column Value: DeviceType, Column Index: DeviceType, Sortable: Yes, Search: Yes
- Column Value: OsType, Column Index: OsType, Sortable: Yes, Search: Yes
- Column Value: OsVersion, Column Index: OsVersion, Sortable: Yes, Search: Yes
- Column Value: DeviceCount, Column Index: DeviceCount, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "TotalDevices": 1,
    "REPORT_TIME": "Nov 15, 2025 03:42 PM",
    "rows": [
        {
            "DeviceType": "FortiGate Firewall Version6",
            "OsType": "FortiOS",
            "devicetypeParam": "FortiGateFirewallVersion6",
            "OsVersion": "[NA]",
            "id": 0,
            "DeviceCount": "1"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemodelinventoryreportprerender"></a>
## Device Model Inventory Report Pre Render

- **Endpoint**: `getDeviceModelInvPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceModelInvPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelinventoryreportprerender

Retrieves metadata for the Device Model Inventory report, such as device group information, PDF export URLs, and report display configuration. Optionally filters by device group context.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceModelInvPrerender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceModelReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceModelReport_RTab",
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
            "selected": true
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
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemodelinventoryreportdata"></a>
## Device Model Inventory Report Data

- **Endpoint**: `getDeviceModelInvReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceModelInvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelinventoryreportdata

Retrieves detailed information about device models present in the network inventory. The response includes a summary of device types, series, models, and counts for all devices matching the specified device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceModelInvReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceModelReport_RTab&DG_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | String | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_DeviceInventory<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: id, Column Index: id, Sortable: No, Search: No
- Column Value: devicetypeParam, Column Index: devicetypeParam, Sortable: No, Search: No
- Column Value: DeviceType, Column Index: DeviceType, Sortable: Yes, Search: Yes
- Column Value: Series, Column Index: Series, Sortable: No, Search: Yes
- Column Value: Model, Column Index: Model, Sortable: No, Search: Yes
- Column Value: DeviceCount, Column Index: DeviceCount, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "TotalDevices": 1,
    "REPORT_TIME": "Nov 15, 2025 03:44 PM",
    "rows": [
        {
            "DeviceType": "FortiGate Firewall Version6",
            "Series": "[NA]",
            "devicetypeParam": "FortiGateFirewallVersion6",
            "Model": "[NA]",
            "id": 0,
            "DeviceCount": "1"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangesreportdata"></a>
## Config Changes Report Data

- **Endpoint**: `getConfigChangesReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getConfigChangesReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangesreportdata

Retrieves a summary of configuration changes detected for devices in the network. The response contains a list of devices, their types, and change statuses, filtered by device group

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getConfigChangesReport?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ISCHANGES | Indicates whether to include only devices with detected configuration changes (`true`) or all (`false`). | boolean | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DENoChangesReport,DEChangesReport<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMOperationStateHolder__OPERATIONSTATUS, Column Index: NCMOperationStateHolder__OPERATIONSTATUS, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "1",
  "page": 1,
  "ISCHANGES": false,
  "rows": [
    {
      "id": 2,
      "cell": [
        2,
        "10.5.X.X",
        "FortiGate Firewall Version6",
        "[NA]",
        0,
        1,
        "ComplianceCheck__SUCCESS",
        ""
      ]
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangesstatusdata"></a>
## Config Changes Status Data

- **Endpoint**: `getconfigChangesStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getconfigChangesStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangesstatusdata

Retrieves a summary of devices with and without configuration changes within the specified device group. The response includes counts, labels, color codes for charting, and grouped data for visualization and reporting.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getconfigChangesStatus?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "DEVICES_WITH_CHANGES": 0,
    "Percentage": "false",
    "Color": [
        "#F4F40B",
        "#46BB7D"
    ],
    "Label": "Number of Devices",
    "DEVICES_WITHOUT_CHANGES": 1,
    "Data": [
        [
            "Devices with Configuration Changes",
            0,
            "#F4F40B"
        ],
        [
            "Devices without Configuration Changes",
            1,
            "#46BB7D"
        ]
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicestatusreportdata"></a>
## Device Status Report Data

- **Endpoint**: `getDeviceStatusReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceStatusReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatusreportdata

Retrieves detailed information about the status of devices in the network inventory. The response provides key data points for each device, including IP addresses, device type, last configuration update, compliance status, and violation details.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceStatusReport?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEDeviceStatus,DENipperConfigAnalysisReport,DENipperSecurityAuditReport<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMPersonality__DISPLAYNAME, Column Index: NCMPersonality__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Column Index: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Sortable: Yes, Search: No
- Column Value: NCMResourcesConfConflict__ISCONFLICT, Column Index: NCMResourcesConfConflict__ISCONFLICT, Sortable: Yes, Search: No
- Column Value: NCMResourceCompStatus__COMPLIANCE_STATUS, Column Index: NCMResourceCompStatus__COMPLIANCE_STATUS, Sortable: Yes, Search: No
- Column Value: view, Column Index: view, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "Oct 31, 2025 16:15 PM",
                false,
                "Violation",
                "View",
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemgmtstatusreportdata"></a>
## Device MGMT Status Report Data

- **Endpoint**: `getDeviceMgmtStatusReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceMgmtStatusReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemgmtstatusreportdata

Retrieves the status of basic device management details for devices in the network inventory. The report includes information on whether device credentials have been provided, the protocol used for communication with each device (such as TELNET or SSH), and the real-time change detection status. Results are displayed based on the specified device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceMgmtStatusReport?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEDevMgmtStatus<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Column Index: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Sortable: Yes, Search: No
- Column Value: NCMCredentialValidity__VALIDITY, Column Index: NCMCredentialValidity__VALIDITY, Sortable: Yes, Search: No
- Column Value: NCMProtocolCombination__DISPLAYNAME, Column Index: NCMProtocolCombination__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: NCMSyslogTrackingState__STATE, Column Index: NCMSyslogTrackingState__STATE, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "Oct 31, 2025 16:15 PM",
                true,
                "TELNET",
                "Disabled",
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceauditreportprerender"></a>
## Device Audit Report Pre Render

- **Endpoint**: `getDeviceAuditPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceAuditPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceauditreportprerender

Retrieves metadata and configuration details for the Device Audit Report, including device group information, export URLs for PDF/CSV, and parameters needed for report generation or UI integration. The response enables filtered reporting and export for selected device groups.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceAuditPrerender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=OperationAuditReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "OperationAuditReport_RTab",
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
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=OperationAuditReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceauditreportdata"></a>
## Device Audit Report Data

- **Endpoint**: `getDeviceAuditReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceAuditReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceauditreportdata

Retrieves a comprehensive audit log detailing which user performed what operation and when, on each device in the specified device group. The report provides visibility into recent activities—such as configuration updates, compliance checks, backups, and script executions—along with their results and execution messages.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceAuditReport?apiKey=********&DG_ID=101&RESOURCEID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| RESOURCEID | Device resource ID for narrowing results to a specific device. | long | - | No |
| DG_ID | Device Group ID for filtering devices by group | long | - | No |
| jqgrid_id | jqgrid_id = DEDevAuditStatus<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMOperationAudit__RESOURCENAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMOperationAudit__RESOURCENAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMOperationAudit__RESOURCENAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMOperationAudit__RESOURCENAME, Column Index: NCMOperationAudit__RESOURCENAME, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__OPERATIONNAME, Column Index: NCMOperationAudit__OPERATIONNAME, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__INVOKEDBY, Column Index: NCMOperationAudit__INVOKEDBY, Sortable: Yes, Search: Yes
- Column Value: NCMOperationAudit__EXECUTEDON, Column Index: NCMOperationAudit__EXECUTEDON, Sortable: Yes, Search: No
- Column Value: NCMOperationAudit__MESSAGE, Column Index: NCMOperationAudit__MESSAGE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 2,
    "records": "57",
    "page": 1,
    "rows": [
        {
            "id": 1059,
            "cell": [
                1059,
                "10.5.X.X",
                "System location & Description Update",
                "FAILURE",
                "admin",
                "Nov 15, 2025 02:05 AM",
                "System location & description update failed",
                ""
            ]
        },
        {
            "id": 1058,
            "cell": [
                1058,
                "10.5.X.X",
                "System location & Description Update",
                "FAILURE",
                "admin",
                "Nov 15, 2025 02:05 AM",
                "System location & description update failed",
                ""
            ]
        },
        {
            "id": 967,
            "cell": [
                967,
                "10.5.X.X",
                "System location & Description Update",
                "FAILURE",
                "admin",
                "Nov 14, 2025 02:05 AM",
                "System location & description update failed",
                ""
            ]
        },
        {
            "id": 966,
            "cell": [
                966,
                "10.5.X.X",
                "System location & Description Update",
                "FAILURE",
                "admin",
                "Nov 14, 2025 02:05 AM",
                "System location & description update failed",
                ""
            ]
        },
        {
            "id": 957,
            "cell": [
... (截斷，完整共 657 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicestatusreportprerender"></a>
## Device Status Report Pre Render

- **Endpoint**: `getDevStatusPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDevStatusPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatusreportprerender

Retrieves metadata and configuration details for the Device Status Report used in network health monitoring. The response provides device group information, export URLs for PDF/CSV, and report parameters required for generating or displaying the report. The result can be filtered by device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDevStatusPrerender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceStatusReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceStatusReport_RTab",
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
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=DeviceStatusReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemgmtstatusreportprerender"></a>
## Device MGMT Status Report Pre Render

- **Endpoint**: `getDevMgmtStatusPrerender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDevMgmtStatusPrerender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemgmtstatusreportprerender

Retrieves metadata and configuration details for the Device Management Status Report. The response includes device group information, export URLs for PDF/CSV, report identifiers, and other parameters needed for report generation or UI integration. The report can be filtered by device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDevMgmtStatusPrerender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceManagementStatusReport_RTab",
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
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangetrendreportdata"></a>
## Config Change Trend Report Data

- **Endpoint**: `getConfigChangeTrendReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getConfigChangeTrendReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangetrendreportdata

Retrieves trend data for configuration changes (authorized and unauthorized) detected across devices in the specified device group. The response provides metadata for export, group selection, and a day-wise summary of change counts.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getConfigChangeTrendReport?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_ConfigChangeTrendReport<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = DATE<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = DATE<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"DATE","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DATE, Column Index: DATE, Sortable: Yes, Search: Yes
- Column Value: Authorized, Column Index: Authorized, Sortable: Yes, Search: Yes
- Column Value: Unauthorized, Column Index: Unauthorized, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigChangeTrendReport_RTab",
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
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 110 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="changetrendreportdata"></a>
## Change Trend Report Data

- **Endpoint**: `getChangeTrendReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getChangeTrendReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#changetrendreportdata

Retrieves details on the number of configuration changes performed on device configurations within a particular period. The response captures both the quantity and the mode of configuration changes—indicating whether changes were made through Network Configuration Manager or directly from outside the application. Results are grouped and displayed based on device group selection.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getChangeTrendReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | String | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| deviceId | Device ID for narrowing results to a specific device. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "yaxis": "Count",
    "dataset": [
        {
            "seriesname": "Authorized",
            "data": [
                [
                    1762686137339,
                    0
                ],
                [
                    1762772537339,
                    0
                ],
                [
                    1762858937339,
                    0
                ],
                [
                    1762945337339,
                    0
                ],
                [
                    1763031737339,
                    0
                ],
                [
                    1763118137339,
                    0
                ],
                [
                    1763204537339,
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
                    1762686137339,
                    0
                ],
                [
                    1762772537339,
                    0
                ],
                [
                    1762858937339,
                    0
                ],
                [
                    1762945337339,
                    0
                ],
                [
                    1763031737339,
... (截斷，完整共 77 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwareinventoryinnerdata"></a>
## Firmware Inventory Inner Data

- **Endpoint**: `getFirmwareInvInnerData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareInvInnerData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryinnerdata

Retrieves detailed information about individual devices' firmware and configuration based on supplied filter criteria. The response provides device-specific details such as series, model, IP address, hostname, and resource ID, matching the specified device group and optional firmware/OS filters. This API enables fine-grained data retrieval for inventory, reporting, or export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareInvInnerData?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DG_ID=305&OSVERSION=15.4(3)M5
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | String | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| userIdforDeviceList | User ID for filtering the device list by user access | long | - | No |
| isUserAccessReport | Flag to indicate if the data retrieval is for user access reporting. | String | - | No |
| OSVERSION | OS version filter (max length 50). | String | - | No |
| OSTYPE | OS type filter (max length 50). | String | - | No |
| DEVICE_TYPE | Device type filter (max length 250). | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_FirmwareInventory_Sub_Grid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = HostName<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = HostName<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"HostName","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: HostName, Column Index: HostName, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: IpAddress, Sortable: Yes, Search: Yes
- Column Value: Series, Column Index: Series, Sortable: No, Search: Yes
- Column Value: Model, Column Index: Model, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "Series": "[NA]",
            "Model": "[NA]",
            "IpAddress": "10.5.X.X",
            "resId": 2,
            "HostName": "10.5.X.X"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceinventoryinnerdata"></a>
## Device Inventory inner Data

- **Endpoint**: `getDeviceInvInnerData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceInvInnerData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceinventoryinnerdata

Retrieves granular inventory details for individual devices within the specified device group. The response includes device-specific data such as IP address, resource ID, and hostname, optionally filtered by device type, model, or series.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceInvInnerData?apiKey=********&DG_ID=305&DEVICE_TYPE=CiscoRouter
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | String | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| DEVICE_TYPE | Device type filter (max length 250). | String | - | No |
| MODEL | Device model filter (max length 50). | String | - | No |
| SERIES | Device series filter (max length 50). | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_DeviceInventory_Sub_Grid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = HostName<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = HostName<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"HostName","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: HostName, Column Index: HostName, Sortable: Yes, Search: Yes
- Column Value: IpAddress, Column Index: IpAddress, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{"rows":[{"IpAddress":"10.5.X.X","resId":2,"HostName":"10.5.X.X"}]}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceresponse"></a>
## Device Response

- **Endpoint**: `getDevResponse`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDevResponse`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceresponse

Retrieves the detailed response or result for a specific operation performed on a device. Use the `OperationId` value from a corresponding entry in the Device Audit Report to view the audit info, command, and device feedback for that operation.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDevResponse?apiKey=********&DeviceId=2&OperationId=10001
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DeviceId | Device resource ID for which the operation was performed. | long | - | No |
| OperationId | Operation ID, obtained from the Device Audit Report response, representing the specific action to query. | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "AUDIT_INFO_AVAILABLE": true,
    "Contents": "[RESPONSE_START][RESPONSE_END][COMMAND_START]Device response not available.[COMMAND_END]",
    "RESOURCENAME": "10.5.X.X",
    "COMMAND_RESPONSE": [
        {
            "DEVICE_RESPOSE": [
                ""
            ],
            "commandClassCode": "green_Code",
            "COMMAND": "Device response not available.",
            "responseClassCode": "grey_Code"
        }
    ],
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="userauditreportdata"></a>
## User Audit Report Data

- **Endpoint**: `getUserAuditReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getUserAuditReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditreportdata

Retrieves information about operations executed by different users within the application. The report includes details on user actions, event descriptions, timestamps, and the associated devices for each activity.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getUserAuditReport?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEUserAudit<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCM_UserAudit__NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCM_UserAudit__NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCM_UserAudit__NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCM_UserAudit__NAME, Column Index: NCM_UserAudit__NAME, Sortable: Yes, Search: Yes
- Column Value: NCM_UserAudit__REASON, Column Index: NCM_UserAudit__REASON, Sortable: Yes, Search: Yes
- Column Value: NCM_UserAudit__LASTACCESSEDTIME, Column Index: NCM_UserAudit__LASTACCESSEDTIME, Sortable: Yes, Search: No
- Column Value: NCM_UserAudit__IPADDRESS, Column Index: NCM_UserAudit__IPADDRESS, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 2,
  "records": "287",
  "page": 1,
  "rows": [
  {
    "id": 1424,
    "cell": [
    1424,
    "admin",
    "Configuration analysis report cannot be generated for this device type for device CiscoRouter140.manageenginge.com.",
    "Nov 15, 2025 16:24 PM",
    "10.5.X.X"
  ]
  },
  {
    "id": 1423,
    "cell": [
    1423,
    "admin",
    "Configuration analysis report cannot be generated for this device type for device 10.5.X.X.",
    "Nov 15, 2025 16:23 PM",
    "10.5.X.X"
  ]
  },
  {
    "id": 1422,
    "cell": [
    1422,
    "admin",
    "User Logged In",
    "Nov 15, 2025 11:27 AM",
    "10.5.X.X"
  ]
  },
  {
    "id": 1421,
    "cell": [
    1421,
    "admin",
    "User Logged In",
    "Nov 14, 2025 12:02 PM",
    "10.5.X.X"
  ]
  },
  {
    "id": 1420,
    "cell": [
    1420,
    "admin",
    "User Logged In",
    "Nov 14, 2025 11:59 AM",
    "10.5.X.X"
  ]
  },
  {
    "id": 1419,
    "cell": [
    1419,
    "admin",
... (截斷，完整共 1257 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="startuprunningconflictreportprerender"></a>
## StartUp Running Conflict Report Pre Render

- **Endpoint**: `getStarupRunningConflictPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getStarupRunningConflictPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#startuprunningconflictreportprerender

Retrieves metadata and configuration details for the Startup-Running Conflict Report. This includes device group information, total device count, export URLs (PDF), report identifiers, and parameters required for generating or displaying the report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getStarupRunningConflictPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "TotalDevices": 15,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ConflictReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "ConflictReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ConflictReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangereportprerender"></a>
## Config Change Report Pre Render

- **Endpoint**: `getConfigChangeReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getConfigChangeReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangereportprerender

Retrieves metadata and configuration details required for generating the Configuration Changes Report. The response includes device group information, total device count, report identifiers, export URLs (PDF/CSV), and relevant details to support report filtering and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getConfigChangeReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "TotalDevices": 15,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigChangesReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
... (截斷，完整共 75 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangetrendreportprerender"></a>
## Config Change Trend Report Pre Render

- **Endpoint**: `getConfigChangeTrendReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getConfigChangeTrendReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangetrendreportprerender

Retrieves metadata and configuration details required for generating the Configuration Change Trend Report. The response provides information about available device groups, descriptions, report identifiers, export URLs (PDF), and relevant parameters for report generation.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getConfigChangeTrendReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigChangeTrendReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="eoleosreportprerender"></a>
## EOL EOS Report Pre Render

- **Endpoint**: `getEOLEOSReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getEOLEOSReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#eoleosreportprerender

Retrieves metadata and configuration details required for generating the End-of-Life Status Report. The response includes export URLs for PDF and CSV, report identifiers, device group information, and parameters needed for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getEOLEOSReportPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceEOLReport_RTab",
    "EXPORT_CSV_URL": "/DeviceEOLReportView.csv?&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&REPORT_TYPE=CSV&fileName=DeviceEOLReport",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "DG_ID": 1,
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&DG_ID=",
    "TITLE": "End-of-life Status Report",
    "REPORT_TIME": "Nov 15, 2025 04:48 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="compliancereportprerender"></a>
## Compliance Report Pre Render

- **Endpoint**: `getComplianceReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getComplianceReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancereportprerender

Retrieves metadata and configuration details required for generating the Compliance Report. The response provides device group information, total devices, export URLs for PDF/CSV, report identifiers, and other relevant parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getComplianceReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "TotalDevices": 15,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ComplianceReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "ComplianceReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ComplianceReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
... (截斷，完整共 75 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="useraccessreportprerender"></a>
## User Access Report Pre Render

- **Endpoint**: `getUserAccessReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getUserAccessReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccessreportprerender

Retrieves metadata and configuration details required for generating the User Access Report. The response includes export URLs for PDF, report identifiers, and additional parameters to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getUserAccessReportPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserAccessReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab",
    "TITLE": "User Access Report",
    "REPORT_TIME": "Nov 15, 2025 04:48 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configuploadreqreportprerender"></a>
## Config Upload Req Report Pre Render

- **Endpoint**: `getConfigUploadReqReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getConfigUploadReqReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configuploadreqreportprerender

Retrieves metadata and configuration details needed for generating the Configuration Upload Request Report. The response includes export URLs for PDF, report identifiers, and other relevant parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getConfigUploadReqReportPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserUploadRequestReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserUploadRequestReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserUploadRequestReport_RTab",
    "TITLE": "Configuration Upload Request Report",
    "REPORT_TIME": "Nov 15, 2025 04:49 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="userauditreportprerender"></a>
## User Audit Report Pre Render

- **Endpoint**: `getUserAuditReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getUserAuditReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditreportprerender

Retrieves metadata and configuration details required for generating the User Audit Report. The response includes export URLs for PDF/CSV, report identifiers, and other parameters to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getUserAuditReportPreRender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserAuditReportView_RTab",
    "EXPORT_CSV_URL": "/UserAuditReportView_RTab.csv?&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab&REPORT_TYPE=CSV&fileName=UserAuditReport",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab",
    "TITLE": "User Audit Report",
    "REPORT_TIME": "Nov 15, 2025 04:49 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="sendreportmail"></a>
## Send Report Mail

- **Endpoint**: `sendReportMail`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/sendReportMail`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#sendreportmail

Sends the specified report as an email to recipient. This API requires authentication and supports a wide range of report types and filters to customize the emailed content.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/sendReportMail?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&PDF_HANDLER_VIEW=GenerateDGReport_PDF&DEVICE_GROUP_ID=1&TO_ADDRESS=noreply%40zohocorp.com&TIME_DURATION=last_7_days
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Report identifier. Must match one of the allowed report types | - | ^(HardwareInventoryReport_RTab\|OSVersionReport_RTab\|DeviceModelReport_RTab\|DeviceStatusReport_RTab\|DeviceManagementStatusReport_RTab\|OperationAuditReport_RTab\|ConflictReport_RTab\|ConfigChangesReport_RTab\|ConfigChangeTrendReport_RTab\|AnnotationReport_RTab\|BackupStatusReport_RTab\|DeviceEOLReport_RTab\|ComplianceReport_RTab\|FirmVulCveReport_RTab\|FirmVulDeviceReport_RTab\|FirmVulVersionReport_RTab\|UserAccessReport_RTab\|UserUploadRequestReport_RTab\|UserAuditReportView_RTab\|ConfigurationReviewReport_RTab\|FvFixTrendReport_RTab\|FvFixTrendCveReport_RTab\|FvDeviceVulnHistoryReport_RTab\|FirmwareVulnerabilityReport_RTab\|OsVersionHistoryReport_RTab\|DeviceCredentialProfilesReport_RTab\|DeviceCredentialsReport_RTab\|FvVulnPatchesReport_RTab)$ | yes |
| PDF_HANDLER_VIEW | PDF handler view parameter associated with the report. | String | - | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(custom\|today\|yesterday\|last_7_days\|last_30_days)$ | No |
| DEVICE_GROUP_ID | Device Group ID for filtering devices by group. | long | - | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| TO_ADDRESS | Recipient's email address. | - | ^[%_+a-zA-Z0-9]([a-zA-Z0-9%_-.']*)@([a-zA-Z0-9_-.]*)(.[a-zA-Z]+)$ | yes |
| vulReportType | Vulnerability report type; accepts `vuln`, `ExposedDevices`, or `VersionDist` | - | ^(vuln\|ExposedDevices\|VersionDist)$ | No |
| SEVERITY | Vulnerability severity filter: accepts comma separated values `critical`, `important`, `moderate`, `low` or `all`. | - | (((critical\|important\|moderate\|low)+)(,(critical\|important\|moderate\|low)+)*)\|(all) | No |
| EXPLOIT | Exploit filter (true/false). Applicable for Vulnerability Reports | boolean | - | No |
| FILTER_VALUE | Report result filter: `ALL`, `SUCCESS`, `FAILURE`, `NOTSTARTED` | - | ^(ALL\|SUCCESS\|FAILURE\|NOTSTARTED\|SUCCESS,FAILURE\|FAILURE,NOTSTARTED\|SUCCESS,NOTSTARTED)$ | No |
| CVEID | CVE identifier | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| FV_SEARCH_KEY | Search keyword. Used in Firmware vulnerability CVE ID report | - | ^[p{L}p{N}-]+$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Report emailed successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updateeol"></a>
## Update EOL

- **Endpoint**: `updateEOL`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/updateEOL`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#updateeol

Used to synchronize End-of-Life (EOL) data with the NCM data center. This API requires authentication and is throttled to allow only 3 requests per minute per application server; after reaching the limit, further attempts are locked for 3 minutes.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/updateEOL?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"EOLGeneratedTime":"Nov 15, 2025 04:59 PM","isSuccess":true}
```

> Rate limit: 3 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configchangeinnerdata"></a>
## Config Change Inner Data

- **Endpoint**: `exeConfigChangeInnerData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exeConfigChangeInnerData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangeinnerdata

Retrieves detailed data about configuration changes performed on devices within the specified device group. The response lists devices, their type, model, and the number of authorized and unauthorized configuration changes, as well as operation status and details.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exeConfigChangeInnerData?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&DG_ID=305
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | String | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEChangeTrendInnerReport<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMOperationStateHolder__OPERATIONSTATUS, Column Index: NCMOperationStateHolder__OPERATIONSTATUS, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "id": 3,
            "cell": [
                3,
                "10.5.X.X",
                "HPE ArubaOS Switch",
                "[NA]",
                0,
                10,
                "ScriptExecution__FAILURE",
                ""
            ]
        },
        {
            "id": 4,
            "cell": [
                4,
                "10.5.X.X",
                "Juniper Router",
                "[NA]",
                0,
                1,
                "ScriptExecution__FAILURE",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                0,
                1,
                "ComplianceCheck__SUCCESS",
                ""
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitycveprerender"></a>
## Firmware Vulnerability CVE Pre Render

- **Endpoint**: `getFirmwareVulnerabilityCVERender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareVulnerabilityCVERender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitycveprerender

Retrieves metadata and configuration details required for generating the Firmware Vulnerabilities Report (by CVE). The response includes device group information, export URLs for PDF/CSV, report identifiers, and other parameters for report generation and export. T

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareVulnerabilityCVERender?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FirmwareVulnerabilityReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "FirmwareVulnerabilityReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FirmwareVulnerabilityReport_RTab&DG_ID=",
    "TITLE": "Firmware Vulnerabilities Report",
    "REPORT_TIME": "Nov 15, 2025 05:18 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitydevicereportprerender"></a>
## Firmware Vulnerability Device Report Pre Render

- **Endpoint**: `getFirmwareVulDeviceReportRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareVulDeviceReportRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitydevicereportprerender

Retrieves metadata and configuration details required for generating the Firmware Vulnerabilities Exposed Device Report. The response includes device group information, export URLs for PDF and CSV, report identifiers, and additional parameters required for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareVulDeviceReportRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FirmVulDeviceReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "FirmVulDeviceReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FirmVulDeviceReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitycvereportprerender"></a>
## Firmware Vulnerability CVE Report Pre Render

- **Endpoint**: `getFirmwareVulCVEReportRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareVulCVEReportRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitycvereportprerender

Retrieves metadata and configuration details required for generating the Firmware Vulnerabilities Report (by CVE). The response includes device group information, export URLs for PDF/CSV, report identifiers, and other parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareVulCVEReportRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FirmVulCveReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "FirmVulCveReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "DG_ID": 1,
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FirmVulCveReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
... (截斷，完整共 75 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilityversionreportprerender"></a>
## Firmware Vulnerability Version Report Pre Render

- **Endpoint**: `getFirmwareVulVersionReportRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmwareVulVersionReportRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityversionreportprerender

Retrieves metadata and configuration details required for generating the Firmware Vulnerabilities Version Distribution Report. The response includes device group information, export URLs for PDF and CSV, report identifiers, and parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmwareVulVersionReportRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FirmVulVersionReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "FirmVulVersionReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FirmVulVersionReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="firmwarevulnerabilitypatchreportprerender"></a>
## Firmware Vulnerability Patch Report Pre Render

- **Endpoint**: `getFirmVulnPatchReportRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFirmVulnPatchReportRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitypatchreportprerender

Retrieves metadata and configuration details required for generating the Vulnerability Patches Report. The response includes device group information, export URLs for PDF/CSV, report identifiers, and other required parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFirmVulnPatchReportRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FvVulnPatchesReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "FvVulnPatchesReport_RTab",
    "EXPORT_CSV_URL": "/NCMDGFirmVulCSVReport.csv?&CUSTOMIZE_DATA_VIEWNAME=FvVulnPatchesReport_RTab&REPORT_TYPE=CSV&fileName=FirmwareVulnerabilityReport&DEVICE_GROUP_ID=1",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "DG_ID": "1",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FvVulnPatchesReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "TITLE": "Vulnerability Patches Report",
    "REPORT_TIME": "Nov 15, 2025 05:21 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatusreportdata"></a>
## BackUp Status Report Data

- **Endpoint**: `getBackupStatusReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getBackupStatusReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusreportdata

Displays the results of configuration backups performed on devices across each device group. The report shows the number of devices with successful backups, failed backups, or pending backups. It is displayed and filtered by device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getBackupStatusReport?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| FILTER_VALUE | ackup status filter. Allowed values: `ALL`, `SUCCESS`, `FAILURE`, `NOTSTARTED`, `SUCCESS,FAILURE`, `FAILURE,NOTSTARTED`, `SUCCESS,NOTSTARTED`. | - | ^(ALL\|SUCCESS\|FAILURE\|NOTSTARTED\|SUCCESS,FAILURE\|FAILURE,NOTSTARTED\|SUCCESS,NOTSTARTED)$ | yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = BackupStatusList<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: NCMBackupStateHolder__BACKUP_STATUS, Column Index: NCMBackupStateHolder__BACKUP_STATUS, Sortable: Yes, Search: Yes
- Column Value: NCMDeviceTemplate__DISPLAYNAME, Column Index: NCMDeviceTemplate__DISPLAYNAME, Sortable: Yes, Search: Yes
- Column Value: NCMResource__SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: NCMResource__MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: NCMBackupStateHolder__TIMESTAMP, Column Index: NCMBackupStateHolder__TIMESTAMP, Sortable: Yes, Search: No
- Column Value: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Column Index: NCMOperationStateHolder__LASTBACKUPOPERATIONTIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "NCMResource__SERIES": "[NA]",
            "NCMDeviceTemplate__DISPLAYNAME": "FortiGate Firewall Version 6",
            "NCMResource__ADDRESS": "10.5.X.X",
            "NCMBackupStateHolder__BACKUP_STATUS": "FAILURE",
            "NCMOperationStateHolder__LASTBACKUPOPERATIONTIME": "Oct 31, 2025 04:15 PM",
            "NCMResource__RESOURCENAME": "10.5.X.X",
            "NCMResource__MODEL": "[NA]",
            "id": 2,
            "NCMBackupStateHolder__TIMESTAMP": "Nov 7, 2025 12:26 PM"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatusreportprerender"></a>
## BackUp Status Report Pre Render

- **Endpoint**: `getBackupStatusReportRenderer`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getBackupStatusReportRenderer`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusreportprerender

Retrieves metadata and configuration details required for generating the Network Backup Status Report. The response includes information such as available device groups, export URLs for PDF, report identifiers, dashboard counts for backup success/failure, and parameters to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getBackupStatusReportRenderer?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "BackupStatusReport_RTab",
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
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 90 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvfixtrendreportprerender"></a>
## FV Fix Trend Report Pre Render

- **Endpoint**: `getFvFixTrendReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFvFixTrendReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvfixtrendreportprerender

Retrieves metadata and configuration details required for generating the Vulnerability Fix Trend Report. The response includes export URLs for PDF, report identifiers, and other relevant parameters needed for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFvFixTrendReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "FvFixTrendReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendReport_RTab",
    "TITLE": "Vulnerability Fix Trend Report",
    "REPORT_TIME": "Nov 15, 2025 05:24 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvfixtrendcvereportprerender"></a>
## FV Fix Trend CVE Report Pre Render

- **Endpoint**: `getFvFixTrendCveReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFvFixTrendCveReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvfixtrendcvereportprerender

Retrieves metadata and configuration details required for generating the Vulnerability Fix Trend CVE Report. The response includes export URLs for PDF, report identifiers, and other relevant parameters needed for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFvFixTrendCveReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendCveReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "FvFixTrendCveReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendCveReport_RTab",
    "TITLE": "Vulnerability Fix Trend Cve Report",
    "REPORT_TIME": "Nov 15, 2025 06:05 PM"
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvdevicevulnhistoryreportprerender"></a>
## FV Device Vuln History Report Pre Render

- **Endpoint**: `getFvDeviceVulnHistoryReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFvDeviceVulnHistoryReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdevicevulnhistoryreportprerender

Retrieves metadata and configuration details required for generating the Device Vulnerability History Report. The response includes device group information, export URL for PDF, report identifiers, and additional parameters for report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFvDeviceVulnHistoryReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FvDeviceVulnHistoryReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "FvDeviceVulnHistoryReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FvDeviceVulnHistoryReport_RTab&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (截斷，完整共 74 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionhistoryreportprerender"></a>
## OS version History Report Pre Render

- **Endpoint**: `getOsVersionHistoryReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getOsVersionHistoryReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistoryreportprerender

Retrieves metadata and configuration details required for generating the OS Version History Report. The response includes device group information, report identifiers, export link parameters, and other relevant values to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getOsVersionHistoryReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "CUSTOMIZE_DATA_VIEWNAME": "OsVersionHistoryReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
... (截斷，完整共 71 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialprofilesreportprerender"></a>
## Device Credential Profiles Report Pre Render

- **Endpoint**: `getDeviceCredentialProfilesReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceCredentialProfilesReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesreportprerender

Retrieves metadata and configuration details required for generating the Device Credential Profiles Report. The response includes device group information, report identifiers, export link parameters, and other relevant values to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceCredentialProfilesReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceCredentialProfilesReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
... (截斷，完整共 71 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialsreportprerender"></a>
## Device Credentials Report Pre Render

- **Endpoint**: `getDeviceCredentialsReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceCredentialsReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsreportprerender

Retrieves metadata and configuration details required for generating the Device Credentials Report. The response includes device group information, report identifiers, export link parameters, and other relevant values to support report generation and export.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceCredentialsReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceCredentialsReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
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
... (截斷，完整共 71 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvdailytrenddata"></a>
## FV Daily Trend Data

- **Endpoint**: `getFVDailyTrendData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFVDailyTrendData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrenddata

Provides daily trend data for device vulnerabilities by CVE. The report lists each CVE, the total number of affected devices, the fixed devices count, and accompanying metadata for trend analysis.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFVDailyTrendData?apiKey=********&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CVEID | CVE identifier | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FVDailyTrendReport,FVDailyTrendCveReport<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMFVFixTrend__DATE<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMFVFixTrend__DATE<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMFVFixTrend__DATE","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: DATE, Column Index: NCMFVFixTrend__DATE, Sortable: No, Search: No
- Column Value: CVEID, Column Index: NCMFVVULNERABILITYDETAILS__CVEID, Sortable: No, Search: No
- Column Value: TOTAL_DEVICES_COUNT, Column Index: NCMFVFixTrend__TOTAL_DEVICES_COUNT, Sortable: No, Search: Yes
- Column Value: FIXED_DEVICES_COUNT, Column Index: NCMFVFixTrend__FIXED_DEVICES_COUNT, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 52,
    "records": "2556",
    "rows": [
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2006-4304",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5708
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2010-5298",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5717
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2025-20151",
            "TOTAL_DEVICES_COUNT": 1,
            "id": 5698
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2006-4304",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5708
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2023-22399",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5713
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2010-5298",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5717
        },
        {
            "DATE": "15-November-2025",
            "FIXED_DEVICES_COUNT": 0,
            "showSubGrid": true,
            "CVEID": "CVE-2024-21599",
            "TOTAL_DEVICES_COUNT": 2,
            "id": 5692
        },
... (截斷，完整共 406 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvdailytrendcvedata"></a>
## FV Daily Trend CVE Data

- **Endpoint**: `getFVDailyTrendDataSubGrid`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFVDailyTrendDataSubGrid`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrendcvedata

Retrieves detailed subgrid information for a specific daily CVE trend report item. The subgrid provides device details (such as OS version, model, state) associated with a given trend identified by its trend ID.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFVDailyTrendDataSubGrid?apiKey=********&TREND_ID=5708
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TREND_ID | Trend ID (from getFVDailyTrendData) for which to retrieve subgrid details. | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FVDailyTrendCveDetails<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: Yes
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: Yes
- Column Value: OSVERSION, Column Index: NCMFVTrendInfo__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: STATE, Column Index: NCMFVTrendInfo__STATE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "rows": [
        {
            "SERIES": "[NA]",
            "OSVERSION": "03.11.12.E",
            "RESOURCENAME": "10.5.X.X",
            "STATE": "Reported",
            "id": 2,
            "MODEL": "[NA]"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "03.11.12.E",
            "RESOURCENAME": "10.5.X.X",
            "STATE": "Reported",
            "id": 4,
            "MODEL": "[NA]"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="fvdailytrendgraphdata"></a>
## FV Daily Trend Graph Data

- **Endpoint**: `getFVDailyTrendGraphData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getFVDailyTrendGraphData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrendgraphdata

Returns graph data for daily trends of device vulnerabilities by CVE. The data is suitable for visualization, showing changes in counts of total and fixed vulnerabilities over time.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getFVDailyTrendGraphData?apiKey=********&CVEID=CVE-2025-20151&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CVEID | CVE identifier | - | ^(CVE\|cve)-(d{4})-(d{4,5})$ | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: `"today"`, `"yesterday"`, `"last_7_days"`, `"last_30_days"`, `"custom"`. | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if `TIME_DURATION` is `"custom"`. | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if `TIME_DURATION` is `"custom"`. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": [
        {
            "seriesname": "Total Vulnerabilities Count",
            "data": [
                [
                    [
                        1762713010006,
                        2096
                    ],
                    [
                        1762799410036,
                        2096
                    ],
                    [
                        1762885810054,
                        1428
                    ],
                    [
                        1762972210003,
                        1428
                    ],
                    [
                        1763058610039,
                        1428
                    ],
                    [
                        1763145010033,
                        1428
                    ]
                ]
            ],
            "type": "area"
        },
        {
            "seriesname": "Fixed Vulnerabilities Count",
            "data": [
                [
                    [
                        1762713010006,
                        668
                    ],
                    [
                        1762799410036,
                        668
                    ],
                    [
                        1762885810054,
                        0
                    ],
                    [
                        1762972210003,
                        0
                    ],
                    [
                        1763058610039,
                        0
                    ],
                    [
                        1763145010033,
... (截斷，完整共 68 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicevulnhistorydata"></a>
## Device Vuln History Data

- **Endpoint**: `getDeviceVulnHistory`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceVulnHistory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicevulnhistorydata

Retrieves vulnerability history and current vulnerability state for a specific device/resource, identified by its resource ID.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceVulnHistory?apiKey=********&resourceId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource ID on which the operation was performed | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FVDeviceCVEHistory<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: OSVERSION, Column Index: NCMResourceFirmwareHistory__OSVERSION, Sortable: No, Search: Yes
- Column Value: UPDATEDTIME, Column Index: NCMCVEHistory__UPDATEDTIME, Sortable: No, Search: Yes
- Column Value: STATE, Column Index: NCMCVEHistory__STATE, Sortable: No, Search: Yes
- Column Value: COMMENT, Column Index: NCMCVEHistory__COMMENT, Sortable: No, Search: Yes

**範例回應** (HTTP 200)

```json
{
  "total": 1,
  "records": "-1",
  "rows": [
    {
      "UPDATEDTIME": "Oct 31, 2025 15:47 PM",
      "OSVERSION": "03.11.12.E",
      "CVEID": "CVE-2025-6549",
      "STATE": "Reported",
      "COMMENT": "[NA]"
    },
    {
      "UPDATEDTIME": "Oct 31, 2025 15:47 PM",
      "OSVERSION": "03.11.12.E",
      "CVEID": "CVE-2025-52989",
      "STATE": "Reported",
      "COMMENT": "[NA]"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="vulndeviceslistdata"></a>
## Vuln Devices List Data

- **Endpoint**: `getVulnDevicesList`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getVulnDevicesList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#vulndeviceslistdata

Retrieves historical vulnerability information for a given device, identified by its resource ID. For each resource, the report details OS type, OS version, model, series, resource name, and counts of vulnerabilities.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getVulnDevicesList?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = FVDeviceHistory<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: No
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: No
- Column Value: OSTYPE, Column Index: NCMResource__OSTYPE, Sortable: Yes, Search: No
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "15",
    "rows": [
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "FortiOS",
            "id": "2",
            "MODEL": "[NA]",
            "VULCOUNT": "334"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "ArubaOS",
            "id": "3",
            "MODEL": "[NA]",
            "VULCOUNT": "0"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "JunOS",
            "id": "4",
            "MODEL": "[NA]",
            "VULCOUNT": "334"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "[NA]",
            "id": "302",
            "MODEL": "[NA]",
            "VULCOUNT": "0"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "[NA]",
            "id": "303",
            "MODEL": "[NA]",
            "VULCOUNT": "0"
        },
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "[NA]",
            "id": "304",
            "MODEL": "[NA]",
            "VULCOUNT": "0"
        },
        {
            "SERIES": "C2951",
... (截斷，完整共 141 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionlistdata"></a>
## OS version List Data

- **Endpoint**: `getOsVersionsList`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getOsVersionsList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionlistdata

Retrieves the list of OS versions for devices in the specified device group. For each device/resource, the response provides OS version, OS type, address, resource name, model, and other identifying information.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getOsVersionsList?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = OsVersionDetails<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: No
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: No
- Column Value: OSTYPE, Column Index: NCMResource__OSTYPE, Sortable: Yes, Search: No
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "showSubGrid": true,
            "ADDRESS": "10.5.X.X",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "FortiOS",
            "id": "2",
            "MODEL": "[NA]"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionhistorydata"></a>
## OS Version History Data

- **Endpoint**: `getOsVersionHistory`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getOsVersionHistory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorydata

Returns an array of OS version history objects for the device. Each record shows when the OS was updated and its version

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getOsVersionHistory?apiKey=********&resourceId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| resourceId | Resource ID on which the operation was performed | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = OsVersionHistory<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMResourceFirmwareHistory__OSVERSION<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMResourceFirmwareHistory__OSVERSION<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMResourceFirmwareHistory__OSVERSION","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: OSVERSION, Column Index: NCMResourceFirmwareHistory__OSVERSION, Sortable: Yes, Search: Yes
- Column Value: UPDATEDTIME, Column Index: NCMResourceFirmwareHistory__UPDATEDTIME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "-1",
    "rows": [
        {
            "UPDATEDTIME": "Oct 31, 2025 15:47 PM",
            "OSVERSION": "03.11.12.E",
            "emptySpace": ""
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialprofilesdata"></a>
## Device Credential Profiles Data

- **Endpoint**: `getDeviceCredentialProfiles`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceCredentialProfiles`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesdata

Retrieves the credential profile information for devices in the specified device group. Each record describes the credential profile associated with a device.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceCredentialProfiles?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DeviceCredentialProfiles<br>Unique identifier for the jqGrid instance. | String | - | No |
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

- Column Value: RESOURCENAME, Column Index: NCMResource__RESOURCENAME, Sortable: Yes, Search: No
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: PROFILENAME, Column Index: NCMSharedProfile__PROFILENAME, Sortable: Yes, Search: No
- Column Value: DISPLAYNAME, Column Index: NCMProtocolCombination__DISPLAYNAME, Sortable: Yes, Search: No
- Column Value: SERIES, Column Index: NCMResource__SERIES, Sortable: Yes, Search: No
- Column Value: MODEL, Column Index: NCMResource__MODEL, Sortable: Yes, Search: No
- Column Value: OSTYPE, Column Index: NCMResource__OSTYPE, Sortable: Yes, Search: No
- Column Value: OSVERSION, Column Index: NCMResource__OSVERSION, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "rows": [
        {
            "DISPLAYNAME": "SSH - TFTP",
            "PROFILENAME": "Cisco140",
            "SERIES": "C2951",
            "OSVERSION": "15.4(3)M5",
            "ADDRESS": "10.5.X.X",
            "RESOURCENAME": "CiscoRouter140.manageenginge.com",
            "OSTYPE": "IOS",
            "id": "305",
            "MODEL": "CISCO2951/K9"
        },
        {
            "DISPLAYNAME": "SSH",
            "PROFILENAME": "Cisco140",
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "ADDRESS": "10.5.X.X",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "[NA]",
            "id": "606",
            "MODEL": "[NA]"
        },
        {
            "DISPLAYNAME": "SSH - SCP",
            "PROFILENAME": "Cisco140",
            "SERIES": "[NA]",
            "OSVERSION": "[NA]",
            "ADDRESS": "10.5.X.X",
            "RESOURCENAME": "10.5.X.X",
            "OSTYPE": "[NA]",
            "id": "603",
            "MODEL": "[NA]"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialsdata"></a>
## Device Credentials Data

- **Endpoint**: `getDeviceCredentials`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceCredentials`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsdata

Retrieves credential details for devices in the specified device group. Each record contains the authentication and connection details for a device/resource.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceCredentials?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DeviceCredentials<br>Unique identifier for the jqGrid instance. | String | - | No |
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
- Column Value: ADDRESS, Column Index: NCMResource__ADDRESS, Sortable: Yes, Search: No
- Column Value: DISPLAYNAME, Column Index: NCMProtocolCombination__DISPLAYNAME, Sortable: No, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "DISPLAYNAME": "TELNET",
            "LoginName": "root",
            "EnablePasswordType": "Password",
            "ADDRESS": "10.5.X.X",
            "RESOURCENAME": "10.5.X.X",
            "EnableUserName": "NA",
            "EnablePrompt": ">",
            "Prompt": ">",
            "id": "2",
            "AuthMode": "Password Auth"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicesandcolumnsofdevicetype"></a>
## Devices And Columns Of Device Type

- **Endpoint**: `getDevicesAndColumnsOfDevType`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDevicesAndColumnsOfDevType`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicesandcolumnsofdevicetype

Get Devices and Columns for Custom Hardware Inventory Report of a Particular Device Template

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDevicesAndColumnsOfDevType?apiKey=********&TYPEID=109
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| TYPEID | Personality Id for the specific device template to get its associated columns and devices | long | - | No |

**範例回應** (HTTP 200)

```json
{
  "columnNames": {
    "SERIES": "SERIES",
    "IMAGEFILENAME": "IMAGEFILENAME",
    "SERIALNUMBER": "SERIALNUMBER",
    "COLUMNVALUE1": "Location",
    "COLUMNVALUE2": "Customer",
    "COLUMNVALUE3": "Custom Column 3",
    "MODEL": "Model",
    "SYSTEMLOCATION": "SYSTEMLOCATION",
    "MACADDRESS": "MACADDRESS",
    "DISPLAYTYPE": "DISPLAYTYPE",
    "OSVERSION": "OSVERSION",
    "SYSTEMDESCRIPTION": "SYSTEMDESCRIPTION",
    "ADDRESS": "IPADDRESS",
    "RESOURCENAME": "RESOURCENAME",
    "OSTYPE": "OSTYPE",
    "SYSTEMCONTACT": "SYSTEMCONTACT"
  },
  "devices": [
    {
      "resourceId": "54xx",
      "resourceName": "10.5.x.x"
    }
  ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addadvancereport"></a>
## Add Advance Report

- **Endpoint**: `addAdvReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/addAdvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#addadvancereport

Creates a custom advanced report for network devices. Allows users to select columns, specify devices or device groups, or build dynamic filter criteria using multiple rules combined by "and/or".

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/addAdvReport?apiKey=********&report_name=MyAdvancedReport&is_public=true&filter_type=criteria&type=NETWORK&criteria_expression=os_version=15.x&selected_ids=[1001,1002]&sel_columns=resourcename,ipaddress,os_version,backup_status
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_name | Name of the report. Allowed characters: letters, numbers, non-BasicLatin, `-`, `_`, `.`, spaces. Max 1000 chars. | - | [p{L}p{N}P{InBasicLatin}-_s.]+ | yes |
| report_desc | Description of the report. ncmBasicTextChars. Max 1000 chars. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| is_public | Whether the report is public or private. | boolean | - | yes |
| similar_devices | (Optional) Whether to consider similar devices. | boolean | - | No |
| filter_type | Filter scope: one of `device`, `device_group`, or `criteria`. | - | ^(device\|device_group\|criteria)$ | yes |
| type | Report type. Only "NETWORK" is supported. | - | ^(NETWORK)$ | yes |
| criteria_expression | Custom criteria expression, alphanumeric and spaces only. Max 100000 chars. | - | ^[a-zA-Z0-9/() ]+$ | No |
| criteria_list | Describes the template structure for advanced report filter criteria.<br>JSON Template: filter_criteria<br>{ "column_id": "string, must match ncmAdvReportColumns regex", "value": "string value to filter on", "comparator": "and or", "condition": "EQUAL, NOT_EQUAL, LIKE, STARTS_WITH, ENDS_WITH, NOT_LIKE"<br>}<br>Field Details<br>column_id<br>Type: String<br>Must match the ncmAdvReportColumns regex (see below).<br>Specifies the report or data column to apply the filter on.<br>value<br>Type: String<br>The value to compare or match to the selected column.<br>comparator<br>Allowed: and or<br>Logical operator for combining multiple filter criteria.<br>condition<br>Allowed: EQUAL, NOT_EQUAL, LIKE, STARTS_WITH, ENDS_WITH, NOT_LIKE<br>Specifies the type of match or comparison for the value.<br>Allowed Columns (ncmAdvReportColumns regex)<br>^(resourcename\|ipaddress\|vendor_name\|device_type\|dt_name\|series\|model\|os_type\|os_version\|mac_address\|img_file\|serial_number\|backup_status\|compliance_status\|startup_conflict\|running_conflict\|oper_status\|managed\|cred_validity\|protocol_combination\|syslog_status\|sys_location\|sys_desc\|sys_contact\|eo_sale\|eo_support\|last_backup\|cc1\|cc2\|cc3\|probe_name\|replacement_product)$ | JSONArray | - | No |
| selected_ids | List of selected resource IDs. Array size 1-5000. | JSONArray | - | No |
| sel_columns | List of selected columns.<br>Allowed columns (Regex):<br>^(resourcename\|ipaddress\|vendor_name\|device_type\|dt_name\|series\|model\|os_type\|os_version\|mac_address\|img_file\|serial_number\|backup_status\|compliance_status\|startup_conflict\|running_conflict\|oper_status\|managed\|cred_validity\|protocol_combination\|syslog_status\|sys_location\|sys_desc\|sys_contact\|eo_sale\|eo_support\|last_backup\|cc1\|cc2\|cc3\|probe_name)$ | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Advanced Report test added successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editadvancereport"></a>
## Edit Advance Report

- **Endpoint**: `editAdvReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/editAdvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editadvancereport

Allows editing of an existing advanced report for network devices. Users specify the report to edit using the report ID and filter ID.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/editAdvReport?apiKey=********&report_id=103&filter_id=203&filter_type=criteria&type=NETWORK&report_name=EditedReport&is_public=true&criteria_expression=os_version=15.x&selected_ids=[1001,1002]&sel_columns=[resourcename,ipaddress,os_version,backup_status]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Identifier of the advanced report to edit | long | - | yes |
| filter_id | Identifier of the advanced report filter | long | - | yes |
| report_name | Name of the report. Allowed characters: letters, numbers, non-BasicLatin, `-`, `_`, `.`, spaces. Max 1000 chars. | - | [p{L}p{N}P{InBasicLatin}-_s.]+ | No |
| report_desc | Description of the report. ncmBasicTextChars. Max 1000 chars. | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| is_public | Whether the report is public or private. | boolean | - | No |
| similar_devices | (Optional) Whether to consider similar devices. | boolean | - | No |
| filter_type | Filter scope: one of `device`, `device_group`, or `criteria`. | - | ^(device\|device_group\|criteria)$ | yes |
| type | Report type. Only "NETWORK" is supported. | - | ^(NETWORK)$ | yes |
| criteria_expression | Custom criteria expression, alphanumeric and spaces only. Max 100000 chars. | - | ^[a-zA-Z0-9/() ]+$ | No |
| criteria_list | Describes the template structure for advanced report filter criteria.<br>JSON Template: filter_criteria<br>{ "column_id": "string, must match ncmAdvReportColumns regex", "value": "string value to filter on", "comparator": "and\|or", "condition": "EQUAL\|NOT_EQUAL\|LIKE\|STARTS_WITH\|ENDS_WITH\|NOT_LIKE"<br>}<br>Field Details<br>column_id<br>Type: String<br>Must match the ncmAdvReportColumns regex.<br>Specifies the report or data column to apply the filter on.<br>value<br>Type: String<br>The value to compare or match to the selected column.<br>comparator<br>Allowed values: and, or<br>Logical operator for combining multiple filter criteria.<br>condition<br>Allowed values: EQUAL, NOT_EQUAL, LIKE, STARTS_WITH, ENDS_WITH, NOT_LIKE<br>Specifies the type of match or comparison for the value.<br>Allowed Columns (ncmAdvReportColumns regex)<br>^(resourcename\|ipaddress\|vendor_name\|device_type\|dt_name\|series\|model\|os_type\|os_version\|mac_address\|img_file\|serial_number\|backup_status\|compliance_status\|startup_conflict\|running_conflict\|oper_status\|managed\|cred_validity\|protocol_combination\|syslog_status\|sys_location\|sys_desc\|sys_contact\|eo_sale\|eo_support\|last_backup\|cc1\|cc2\|cc3\|probe_name\|replacement_product)$ | JSONArray | - | No |
| selected_ids | List of selected resource IDs. Array size 1-5000. | JSONArray | - | No |
| sel_columns | List of selected columns.<br>Allowed columns (Regex): ^(resourcename\|ipaddress\|vendor_name\|device_type\|dt_name\|series\|model\|os_type\|os_version\|mac_address\|img_file\|serial_number\|backup_status\|compliance_status\|startup_conflict\|running_conflict\|oper_status\|managed\|cred_validity\|protocol_combination\|syslog_status\|sys_location\|sys_desc\|sys_contact\|eo_sale\|eo_support\|last_backup\|cc1\|cc2\|cc3\|probe_name)$ | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Advanced Report test edited successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deleteadvancereport"></a>
## Delete Advance Report

- **Endpoint**: `deleteAdvReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/deleteAdvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deleteadvancereport

Deletes one or more advanced reports for network devices. Specify the IDs of the reports to delete.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/deleteAdvReport?apiKey=********&report_id=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Array of advanced report IDs to delete. Array size 1—1000 | JSONArray | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Advanced Report(s) deleted successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getadvancereportdetails"></a>
## Get Advance Report Details

- **Endpoint**: `getAdvReportDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getAdvReportDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportdetails

Retrieves the detailed column configuration for a specified advanced report by its report ID. Returns the list of all columns available for selection or display in the report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getAdvReportDetails?apiKey=********&report_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Identifier of the advanced report | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "columns_list": [
        {
            "name": "Backup Status",
            "id": "backup_status"
        },
        {
            "name": "Baseline Conflict",
            "id": "running_conflict"
        },
        {
            "name": "Compliance Status",
            "id": "compliance_status"
        },
        {
            "name": "Credentials Status",
            "id": "cred_validity"
        },
        {
            "name": "Custom Column 1",
            "id": "cc1"
        },
        {
            "name": "Custom Column 2",
            "id": "cc2"
        },
        {
            "name": "Custom Column 3",
            "id": "cc3"
        },
        {
            "name": "Device Template",
            "id": "dt_name"
        },
        {
            "name": "Device Type",
            "id": "device_type"
        },
        {
            "name": "End Of Sale Date",
            "id": "eo_sale"
        },
        {
            "name": "End Of Support Date",
            "id": "eo_support"
        },
        {
            "name": "Host Name",
            "id": "resourcename"
        },
        {
            "name": "IP Address",
            "id": "ipaddress"
        },
        {
            "name": "Image File Name",
            "id": "img_file"
        },
        {
            "name": "Last Backup at",
... (截斷，完整共 124 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getadvancereportlist"></a>
## Get Advance Report List

- **Endpoint**: `getAdvReportList`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getAdvReportList`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportlist

Retrieves all available advanced reports, including their metadata, type, and whether they can be edited or are system defaults.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getAdvReportList?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = DEAdvancedReportList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMAdvancedReports__NAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMAdvancedReports__NAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMAdvancedReports__NAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NAME, Column Index: NCMAdvancedReports__NAME, Sortable: Yes, Search: Yes
- Column Value: DESCRIPTION, Column Index: NCMAdvancedReports__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: TYPE, Column Index: NCMAdvancedReports__TYPE, Sortable: Yes, Search: Yes
- Column Value: FILTER_TYPE, Column Index: NCMDeviceFilters__FILTER_TYPE, Sortable: Yes, Search: Yes
- Column Value: LAST_MODIFIED_TIME, Column Index: NCMAdvancedReports__LAST_MODIFIED_TIME, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "9",
    "page": 1,
    "rows": [
        {
            "LAST_MODIFIED_TIME": "[NA]",
            "DESCRIPTION": "This report contains data of the devices whose backup has failed ",
            "FILTER_TYPE": "criteria",
            "id": 8,
            "IS_PUBLIC": true,
            "USER_NAME": "admin",
            "IS_DEFAULT": true,
            "TYPE": "NETWORK",
            "IS_EDITABLE": false,
            "NAME": "Backup Failed Devices Report"
        },
        {
            "LAST_MODIFIED_TIME": "[NA]",
            "DESCRIPTION": "This report contains data of the devices that have change detection enabled in your network",
            "FILTER_TYPE": "criteria",
            "id": 7,
            "IS_PUBLIC": true,
            "USER_NAME": "admin",
            "IS_DEFAULT": true,
            "TYPE": "NETWORK",
            "IS_EDITABLE": false,
            "NAME": "Change Detection Enabled Devices Report"
        },
        {
            "LAST_MODIFIED_TIME": "[NA]",
            "DESCRIPTION": "This report contains inventory data of all Cisco devices in your network",
            "FILTER_TYPE": "criteria",
            "id": 1,
            "IS_PUBLIC": true,
            "USER_NAME": "admin",
            "IS_DEFAULT": true,
            "TYPE": "NETWORK",
            "IS_EDITABLE": false,
            "NAME": "Cisco Devices Inventory Report"
        },
        {
            "LAST_MODIFIED_TIME": "[NA]",
            "DESCRIPTION": "This report contains inventory data of all Cisco switches in your network",
            "FILTER_TYPE": "criteria",
            "id": 2,
            "IS_PUBLIC": true,
            "USER_NAME": "admin",
            "IS_DEFAULT": true,
            "TYPE": "NETWORK",
            "IS_EDITABLE": false,
            "NAME": "Cisco Switches Inventory Report"
        },
        {
            "LAST_MODIFIED_TIME": "Oct 31, 2025 19:10 PM",
            "DESCRIPTION": "ExportDeviceBasicDetails",
            "FILTER_TYPE": "device_group",
            "id": 301,
            "IS_PUBLIC": false,
            "USER_NAME": "admin",
... (截斷，完整共 115 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="exportadvancereport"></a>
## Export Advance Report

- **Endpoint**: `exportAdvReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/exportAdvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#exportadvancereport

Exports the specified advanced report in the desired file format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/exportAdvReport?apiKey=********&report_id=101&export_type=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Identifier of the advanced report to export (must be provided). | long | - | yes |
| export_type | Export format to use: "xlsx", "csv", or "pdf". | - | ^(xlsx\|csv\|pdf)$ | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getadvancereportmeta"></a>
## Get Advance Report Meta

- **Endpoint**: `getAdvReportMeta`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getAdvReportMeta`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportmeta

Retrieves metadata about a specific advanced report, including the report description, type, column names, and details about each column’s configuration.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getAdvReportMeta?apiKey=********&report_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Identifier of the advanced report | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "report_id": 5,
    "report_desc": "This report contains inventory data of all Juniper devices in your network",
    "report_type": "NETWORK",
    "column_names": [
        "",
        "Host Name",
        "IP Address",
        "Series",
        "Model",
        "OS Type",
        "OS Version",
        "Last Operation Status",
        "Compliance Status",
        ""
    ],
    "report_name": "Juniper Inventory Report",
    "column_models": [
        {
            "formatter": "",
            "search": "",
            "hidden": true,
            "displayName": "",
            "classes": "",
            "searchtype": "",
            "hidedlg": true,
            "name": "id",
            "index": "id",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "Host Name",
            "classes": "",
            "searchtype": "",
            "name": "resourcename",
            "index": "NCMResource__RESOURCENAME",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "IP Address",
            "classes": "",
            "searchtype": "",
            "name": "ipaddress",
            "index": "NCMResource__ADDRESS",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "Series",
            "classes": "",
            "searchtype": "",
            "name": "series",
... (截斷，完整共 132 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="loadadvancereport"></a>
## Load Advance Report

- **Endpoint**: `loadAdvReport`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/loadAdvReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#loadadvancereport

Retrieves the result data for the specified advanced report by its unique report ID.Retrieve all current report rows and field values for a given advanced report. Data fields returned correspond to the columns selected/configured for the report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/loadAdvReport?apiKey=********&report_id=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| report_id | Identifier of the advanced report | long | - | yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "ipaddress": "10.5.X.X",
            "series": "[NA]",
            "os_type": "JunOS",
            "os_version": "[NA]",
            "OPERATIONSTATUS": "FAILURE",
            "OPERATIONTYPE": "ScriptExecution",
            "model": "[NA]",
            "id": 4,
            "resourcename": "10.5.X.X",
            "compliance_status": "Violation"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="addnewcustomreport"></a>
## Add New Custom Report

- **Endpoint**: `addNewCustomReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/addNewCustomReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#addnewcustomreport

Creates a new custom report for network devices or device groups. Reports can be tailored using columns, device selections, criteria, and compliance policies/rules. Users can:
- Select Devices or Device Groups: Handpick specific devices or choose device groups to include in the report.
- Choose Columns & Compliance Options: Select exactly which columns (data fields) or compliance options to display in the report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/addNewCustomReport?apiKey=********&REPORTNAME=NetworkReport1&DESCRIPTION=Devices%20health%20check&REPORTOPTION=Device&REPORTTYPE=network_report&SELECTEDDEVICES=[1001,1002,1003]&DEVICETYPE=14&SELECTEDREPORTCOLS=[resourcename,ipaddress,os_version,backup_status]&IS_ADD=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTNAME | Name of the report | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | No |
| DESCRIPTION | Description of the report | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| REPORTOPTION | Report scope. Must be `Device` or `DeviceGroup` | - | ^(Device\|DeviceGroup)$ | No |
| REPORTTYPE | Type of the report.Must be `network_report` or `compliance_report` | - | ^(network_report\|compliance_report)$ | No |
| SELECTEDDEVICES | Resource ids of the devices | JSONArray | - | No |
| DEVICETYPE | Device type | long | - | No |
| SELECTEDDEVICEGROUP | Device Group ID for filtering devices by group. | long | - | No |
| SELECTEDREPORTCOLS | Array of selected columns | JSONArray | - | No |
| SELECTEDRULES | Array of selected rules | JSONArray | - | No |
| SELECTEDRULEGROUPS | Array of selected rule groups | JSONArray | - | No |
| SELECTEDPOLICIES | Array of selected policies | JSONArray | - | No |
| SHOWONLY | For Compliance report. Allowed Values: `ALL_RULES`, `VIOLATED_RULES_ONLY`, or `COMPLIANT_RULES_ONLY`. | - | ^(ALL_RULES\|VIOLATED_RULES_ONLY\|COMPLIANT_RULES_ONLY)$ | No |
| IS_ADD | Flag to indicate report creation | boolean | - | No |
| REPORTID | Unique identifier for the custom report. | long | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Report has been successfully added","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="editcustomreport"></a>
## Edit Custom Report

- **Endpoint**: `editCustomReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/editCustomReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editcustomreport

Retrieves detailed information about an already added (existing) custom report. The response returns all relevant metadata, selected devices, compliance settings, device types, and other report configuration details.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/editCustomReport?apiKey=********&REPORTID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID |  | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "isCompPolicy": true,
    "isCompRG": false,
    "reportName": "tets",
    "isCompRule": false,
    "reportOption": "Device",
    "compUnselectedDGMap": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group"
    },
    "nwUnselectedDevices": {},
    "compUnselectedDevices": {
        "310": "10.5.X.X",
        "3": "10.5.X.X",
        "4": "10.5.X.X",
        "302": "10.5.X.X",
        "303": "10.5.X.X",
        "304": "10.5.X.X",
        "602": "10.5.X.X",
        "305": "CiscoRouter140.manageenginge.com",
        "603": "10.5.X.X",
        "306": "10.5.X.X",
        "307": "10.5.X.X",
        "308": "10.5.X.X",
        "605": "10.5.X.X",
        "606": "10.5.X.X"
    },
    "nwUnselectedDG": [],
    "reportType": "compliance_report",
    "reportingOption": "ALL_RULES",
    "reportDesc": "dd",
    "nwSelectedDevices": {},
    "selectedCompPolicy": [
        "4",
        "3",
        "2",
        "1",
        "301"
    ],
    "compSelectedDevices": {
        "2": "10.5.X.X"
    },
    "devTypes": [
        {
            "name": "3Com 5500 Series Switch",
            "typeid": "128"
        },
        {
            "name": "3Com Switch",
            "typeid": "12"
        },
        {
            "name": "Adtran 800 Series Netvanta Router",
            "typeid": "123"
        },
... (截斷，完整共 1198 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="updatecustomreport"></a>
## Update Custom Report

- **Endpoint**: `updateCustomReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/updateCustomReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#updatecustomreport

Allows editing of an existing custom report for devices or compliance.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/updateCustomReport?apiKey=********&REPORTID=1001&REPORTNAME=UpdatedNetworkReport&DESCRIPTION=Updated%20device%20info&REPORTOPTION=Device&REPORTTYPE=network_report&SELECTEDDEVICES=[1001,1002,1003]&DEVICETYPE=14&SELECTEDREPORTCOLS=[resourcename,ipaddress,os_version,backup_status]&IS_ADD=true
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTNAME | Name of the report | - | [p{L}p{N}P{InBasicLatin}-_s./]+ | No |
| DESCRIPTION | Description of the report | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |
| REPORTOPTION | Report scope. Must be `Device` or `DeviceGroup` | - | ^(Device\|DeviceGroup)$ | No |
| REPORTTYPE | Type of the report.Must be `network_report` or `compliance_report` | - | ^(network_report\|compliance_report)$ | No |
| SELECTEDDEVICES | Resource ids of the devices | JSONArray | - | No |
| DEVICETYPE | Device type | long | - | No |
| SELECTEDDEVICEGROUP | Device Group ID for filtering devices by group. | long | - | No |
| SELECTEDREPORTCOLS | Array of selected columns | JSONArray | - | No |
| SELECTEDRULES | Array of selected rules | JSONArray | - | No |
| SELECTEDRULEGROUPS | Array of selected rule groups | JSONArray | - | No |
| SELECTEDPOLICIES | Array of selected policies | JSONArray | - | No |
| SHOWONLY | For Compliance report. Allowed Values: `ALL_RULES`, `VIOLATED_RULES_ONLY`, or `COMPLIANT_RULES_ONLY`. | - | ^(ALL_RULES\|VIOLATED_RULES_ONLY\|COMPLIANT_RULES_ONLY)$ | No |
| IS_ADD | Flag to indicate report creation | boolean | - | No |
| REPORTID | Unique identifier for the custom report. | long | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Report has been successfully updated","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="showcustomreportdetails"></a>
## Show Custom Report Details

- **Endpoint**: `showCustomReportDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/showCustomReportDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#showcustomreportdetails

Retrieves the result column's data for an existing hardware custom report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/showCustomReportDetails?apiKey=********&REPORTID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID | Unique identifier for the custom report. | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "page": 1,
    "rows": [
        {
            "id": 605,
            "cell": [
                605,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 602,
            "cell": [
                602,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 305,
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                18,
                64,
                1,
                52
            ]
        },
        {
            "id": 4,
            "cell": [
                4,
                "10.5.X.X",
                30,
                75,
                1,
                29
            ]
        },
        {
            "id": 306,
... (截斷，完整共 170 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listofcustomreport"></a>
## List Of Custom Report

- **Endpoint**: `getListOfCustomReports`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getListOfCustomReports`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#listofcustomreport

Retrieves default and all user-created custom reports, including hardware inventory and compliance reports, with their IDs, names, descriptions, and types.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getListOfCustomReports?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = DECustomReportList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMCustomReportDefinition__REPORTNAME<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMCustomReportDefinition__REPORTNAME<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMCustomReportDefinition__REPORTNAME","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMCustomReportDefinition__ReportName, Column Index: NCMCustomReportDefinition__REPORTNAME, Sortable: Yes, Search: Yes
- Column Value: NCMCustomReportDefinition__Description, Column Index: NCMCustomReportDefinition__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMCustomReportDefinition__ReportType, Column Index: NCMCustomReportDefinition__REPORTTYPE, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "10",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "Cisco Router Chassis Details",
                "This report contains the Chassiss Details of all Cisco Routers",
                "network_report"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "Cisco Router General Properties",
                "This report contains the general properties of all Cisco Routers",
                "network_report"
            ]
        },
        {
            "id": 4,
            "cell": [
                4,
                "Cisco Switch Chassis Details",
                "This report contains the Chassiss Details of all Cisco Switch",
                "network_report"
            ]
        },
        {
            "id": 3,
            "cell": [
                3,
                "Cisco Switch General Properties",
                "This report contains the general properties of all Cisco Switch",
                "network_report"
            ]
        },
        {
            "id": 7,
            "cell": [
                7,
                "CiscoIOSPolicy report for CiscoRouters",
                "This report contains the CiscoIOSpolicy details of all Cisco Routers",
                "compliance_report"
            ]
        },
        {
            "id": 8,
            "cell": [
                8,
                "CiscoIOSPolicy report for CiscoSwitch",
                "This report contains the CiscoIOSpolicy details of all Cisco Switch",
                "compliance_report"
            ]
        },
        {
... (截斷，完整共 97 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customreportcolumnnameandmodel"></a>
## Custom Report Column Name and Model

- **Endpoint**: `getCustomReportColNameandModels`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getCustomReportColNameandModels`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customreportcolumnnameandmodel

Retrieves metadata for the columns used in a specific custom (network or compliance) report, including display names and model configuration for each column.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getCustomReportColNameandModels?apiKey=********&REPORTID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID |  | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "reportType": "network_report",
    "dataUrl": "",
    "apiUrl": "/client/api/json/ncmreports/showCustomReportDetails",
    "colModelList": [
        {
            "search": false,
            "hidden": true,
            "name": "",
            "index": "",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "hostName",
            "index": "hostName",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "CPU",
            "index": "CPU",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Configuration Register",
            "index": "Configuration Register",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "DRAM Size",
            "index": "DRAM Size",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Flash Size",
            "index": "Flash Size",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Model Revision Number",
            "index": "Model Revision Number",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Motherboard Assembly Number",
            "index": "Motherboard Assembly Number",
            "sortable": false
... (截斷，完整共 108 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="hardwareinventorycsvreport"></a>
## Hardware Inventory CSV Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventorycsvreport

Generates and exports Hardware Inventory Report in CSV format

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: HardwareInventoryReport_RTab | - | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversioncsvxlsxreport"></a>
## OS Version CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversioncsvxlsxreport

Generates and exports OS version CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(OSVersionReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemodelcsvxlsxreport"></a>
## Device Model CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelcsvxlsxreport

Generates and exports device model CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceModelReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceModelReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicemanagementstatuscsvxlsxreport"></a>
## Device Management Status CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemanagementstatuscsvxlsxreport

Generates and exports device management status CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceManagementStatusReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicestatuscsvxlsxreport"></a>
## Device Status CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatuscsvxlsxreport

Generates and exports device status CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceStatusReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceStatusReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="operationauditcsvxlsxreport"></a>
## Operation Audit CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#operationauditcsvxlsxreport

Generates and exports operation audit CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OperationAuditReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(OperationAuditReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="conflictcsvxlsxreport"></a>
## Conflict CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#conflictcsvxlsxreport

Generates and exports conflict CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConflictReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConflictReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationchangeannotationcsvxlsxreport"></a>
## Configuration Change Annotation CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationchangeannotationcsvxlsxreport

Generates and exports configuration change annotation CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=AnnotationReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(AnnotationReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deviceeolcsvxlsxreport"></a>
## Device EOL CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceeolcsvxlsxreport

Generates and exports device end-of-life (EOL) CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceEOLReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="compliancecsvxlsxreport"></a>
## Compliance CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancecsvxlsxreport

Generates and exports compliance CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ComplianceReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ComplianceReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="useraccesscsvxlsxreport"></a>
## User Access CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccesscsvxlsxreport

Generates and exports user access CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(UserAccessReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="userauditcsvxlsxreport"></a>
## User Audit CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditcsvxlsxreport

Generates and exports user audit CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(UserAuditReportView_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="configurationreviewcsvxlsxreport"></a>
## Configuration Review CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreviewcsvxlsxreport

Generates and exports Configuration Review CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=PCIReviewReport_RTab&DG_ID=1&exportType=xlsx
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(ConfigurationReviewReport_RTab)$ | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionhistorycsvxlsxreport"></a>
## OS Version History CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorycsvxlsxreport

Generates and exports OS version history CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OsVersionHistoryReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(OsVersionHistoryReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialprofilescsvxlsxreport"></a>
## Device Credential Profiles CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilescsvxlsxreport

Generates and exports device credential profiles CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialProfilesReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceCredentialProfilesReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialscsvxlsxreport"></a>
## Device Credentials CSV XLSX Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialscsvxlsxreport

Generates and exports device credentials CSV/XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialsReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | no |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | ^(DeviceCredentialsReport_RTab)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatuscsvreport"></a>
## BackUp Status CSV Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuscsvreport

This API is used to generate and fetch the Network Backup Status Report, which provides statistics on configuration backup operations for devices. The report groups results by device group and shows the number of devices successfully backed up, the number of backup failures, and devices not backed up. It can be filtered by device group and backup status using query parameters. This report export data in csv format

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&DG_ID=1&FILTER_VALUE=ALL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| FILTER_VALUE | Status filter for backup results. Restricts the report to show only the chosen backup status (or combination). \| ALL, SUCCESS, FAILURE, NOTSTARTED, SUCCESS,FAILURE, FAILURE,NOTSTARTED, SUCCESS,NOTSTARTED | - | ^(ALL\|SUCCESS\|FAILURE\|NOTSTARTED\|SUCCESS,FAILURE\|FAILURE,NOTSTARTED\|SUCCESS,NOTSTARTED)$ | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| TIME_DURATION | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". | - | ^(today\|yesterday\|last_7_days\|last_30_days\|custom)$ | No |
| START_TIME | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| END_TIME | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". | long | - | No |
| exportType | File format of the exported report.Allowed values : csv or xlsx | - | ^(csv\|xlsx)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customcsvreport"></a>
## Custom CSV Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customcsvreport

Generates and exports the results of a Custom Hardware Inventory Report or Compliance Report, created from scratch.
This API allows users to handpick devices or device groups and select specific columns or compliance options for their report. Report will be exported in CSV format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomReports_RTab&REPORTID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID | Unique identifier for the custom report to export. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customtemplateresultcsvreport"></a>
## Custom Template Result CSV Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultcsvreport

Generates and exports the results of configlet execution as a CSV.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Unique identifier of the configlet execution whose details are to be retrieved. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: CustomTemplateResultView, RestApiCustomTemplateResultView | - | - | No |
| RESOURCE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="discoverycsvreport"></a>
## Discovery CSV Report

- **Endpoint**: `NCMReportCSVGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportCSVGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#discoverycsvreport

Generate Report in the form of CSV."DiscoveryReport_RTab"

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DiscoveryReport_RTab&PROFILE_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| PROFILE_ID | Unique identifier for the profile | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Example: DiscoveryReport_RTab | - | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="showcompliancecustomdetails"></a>
## Show Compliance Custom Details

- **Endpoint**: `showComplianceCustomReportsDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/showComplianceCustomReportsDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#showcompliancecustomdetails

Retrieves the result column's data for an existing Compliance Custom Report Details

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/showComplianceCustomReportsDetails?apiKey=********&REPORT_ID=101&RESOURCE_ID=301
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORT_ID | Unique identifier for the custom report. | long | - | yes |
| RESOURCE_ID | Resource id of the device | long | - | yes |
| jqgrid_id | jqgrid_id = DENCMComplianceCRStatus<br>Unique identifier for the jqGrid instance. | String | - | No |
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

**範例回應** (HTTP 200)

```json
{
    "page": 1,
    "rows": [
        {
            "id": 305,
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                1,
                1,
                1,
                3
            ]
        },
        {
            "id": 606,
            "cell": [
                606,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="hardwareinventoryxlsxreport"></a>
## Hardware Inventory XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventoryxlsxreport

Generates and exports hardware inventory XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="osversionxlsxreport"></a>
## OS Version XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionxlsxreport

Generates and exports os version XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OSVersionReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialprofilesxlsxreport"></a>
## Device Credential Profiles XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesxlsxreport

Generates and exports device credential profiles XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialProfilesReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="devicecredentialsxlsxreport"></a>
## Device Credentials XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsxlsxreport

Generates and exports device credentials XLSX report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DeviceCredentialsReport_RTab&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate. | - | - | No |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customxlsxreport"></a>
## Custom XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customxlsxreport

Generates and exports the results of a Custom Hardware Inventory Report or Compliance Report, created from scratch.
This API allows users to handpick devices or device groups and select specific columns or compliance options for their report. Report will be exported in XLSX format.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomReports_RTab&REPORTID=5
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID | Unique identifier for the custom report. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Value: CustomReports_RTab | - | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="backupstatusxlsxreport"></a>
## BackUp Status XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusxlsxreport

Generates and exports the Network Backup Status Report in XLS format.
It provides detailed results of device configuration backups, showing the number of devices that are successfully backed up, have failed backups, or have not started backups, grouped by device group.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&DG_ID=101&FILTER_VALUE=ALL
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| FILTER_VALUE | Status filter for backup results. Restricts the report to show only the chosen backup status (or combination). \| ALL, SUCCESS, FAILURE, NOTSTARTED, SUCCESS,FAILURE, FAILURE,NOTSTARTED, SUCCESS,NOTSTARTED | - | ^(ALL\|SUCCESS\|FAILURE\|NOTSTARTED\|SUCCESS,FAILURE\|FAILURE,NOTSTARTED\|SUCCESS,NOTSTARTED)$ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customtemplateresultxlsxreport"></a>
## Custom Template Result XLSX Report

- **Endpoint**: `NCMReportXLSGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportXLSGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultxlsxreport

Generates and exports the results of configlet execution as a XLS.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Unique identifier of the configlet execution whose details are to be retrieved. | long | - | No |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: CustomTemplateResultView, RestApiCustomTemplateResultView | - | - | No |
| RESOURCE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="customtemplateresulttextreport"></a>
## CustomTemplate Result Text Report

- **Endpoint**: `NCMReportTextGenerator`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/NCMReportTextGenerator`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresulttextreport

Generates and exports the results of configlet execution as a Text

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/NCMReportTextGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| EXECUTION_ID | Unique identifier of the configlet execution whose details are to be retrieved. | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | Specifies the report tab identifier that determines which report type to generate.<br>Allowed Values: CustomTemplateResultView, RestApiCustomTemplateResultView | - | - | No |
| RESOURCE_ID | Resource id of the device | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
""
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="annotationreportprerender"></a>
## Annotation Report Pre Render

- **Endpoint**: `getAnnotationReportPreRender`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getAnnotationReportPreRender`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#annotationreportprerender

This pre-renders settings and metadata for the "Configuration Change Annotation Report." It provides all available device groups, group descriptions, selected group status, and information for exporting the report as PDF.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getAnnotationReportPreRender?apiKey=********&DG_ID=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Device Group ID for filtering devices by group. | long | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=AnnotationReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "AnnotationReport_RTab",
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
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletecustomreport"></a>
## Delete Custom Report

- **Endpoint**: `deleteCustomReport`
- **Method**: `POST`
- **Path**: `/api/json/ncmreports/deleteCustomReport`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deletecustomreport

Delete Custom Report

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/deleteCustomReport?apiKey=********&REPORTID=[101,102,103]
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| REPORTID | Unique identifier for the custom report. | JSONArray | - | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Report has been successfully deleted","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getdeviceauditfilterdetails"></a>
## Get Device Audit Filter Details

- **Endpoint**: `getDeviceAuditFilterDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getDeviceAuditFilterDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getdeviceauditfilterdetails

Retrieves the available filter details for the Device Audit report.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getDeviceAuditFilterDetails?apiKey=********&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group | long | - | No |

**範例回應** (HTTP 200)

```json
{
    "data": [
        {
            "name": "Operation Performed",
            "options": [
                {
                    "name": "Backup",
                    "value": "Backup"
                },
                {
                    "name": "Compliance Check",
                    "value": "Compliance Check"
                },
                {
                    "name": "System location & Description Update",
                    "value": "System location & Description Update"
                }
            ],
            "id": "OPERATIONNAME",
            "filterType": "multiSelect",
            "apiParam": "OPERATIONNAME"
        },
        {
            "name": "Invoked By",
            "options": [
                {
                    "name": "admin",
                    "value": "admin"
                }
            ],
            "id": "INVOKEDBY",
            "filterType": "multiSelect",
            "apiParam": "INVOKEDBY"
        },
        {
            "name": "Executed At",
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
... (截斷，完整共 73 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getbackuphealthdata"></a>
## Get Backup Health Data

- **Endpoint**: `getBackupHealthData`
- **Method**: `GET`
- **Path**: `/api/json/ncmreports/getBackupHealthData`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getbackuphealthdata

Retrieves the backup health data for the selected devices.

**範例 URL**

```
http://localhost:8060/api/json/ncmreports/getBackupHealthData?apiKey=********&DG_ID=1
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group | long | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |
| jqgrid_id | jqgrid_id = NCM_BackupHealthDataGrid<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = RESOURCEID<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = RESOURCEID<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"RESOURCEID","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: RESOURCEID, Column Index: RESOURCEID, Sortable: Yes, Search: Yes
- Column Value: HOSTNAME, Column Index: HOSTNAME, Sortable: Yes, Search: Yes
- Column Value: IPADDRESS, Column Index: IPADDRESS, Sortable: Yes, Search: Yes
- Column Value: MANAGED_STATUS, Column Index: MANAGED_STATUS, Sortable: Yes, Search: Yes
- Column Value: IS_LAST_BACKUP_SUCCESS, Column Index: IS_LAST_BACKUP_SUCCESS, Sortable: Yes, Search: Yes
- Column Value: LAST_BACKUP_MESSAGE, Column Index: LAST_BACKUP_MESSAGE, Sortable: Yes, Search: Yes
- Column Value: FILE_TYPE, Column Index: FILE_TYPE, Sortable: Yes, Search: Yes
- Column Value: COMPLIANCE_STATUS, Column Index: COMPLIANCE_STATUS, Sortable: Yes, Search: Yes
- Column Value: IS_BACKUP_MISSING, Column Index: IS_BACKUP_MISSING, Sortable: Yes, Search: Yes
- Column Value: LATEST_CONFIGURATION_SAVED_AT, Column Index: LATEST_CONFIGURATION_SAVED_AT, Sortable: Yes, Search: Yes
- Column Value: LAST_BACKUP_EXECUTED_ON, Column Index: LAST_BACKUP_EXECUTED_ON, Sortable: Yes, Search: Yes
- Column Value: LAST_SUCCESSFUL_BACKUP_EXECUTED_ON, Column Index: LAST_SUCCESSFUL_BACKUP_EXECUTED_ON, Sortable: Yes, Search: Yes
- Column Value: NUMBER_OF_DAYS_SINCE_NEW_BACKUP_SAVED, Column Index: NUMBER_OF_DAYS_SINCE_NEW_BACKUP_SAVED, Sortable: Yes, Search: Yes
- Column Value: NUMBER_OF_DAYS_SINCE_LAST_BACKUP_TRIGGERED, Column Index: NUMBER_OF_DAYS_SINCE_LAST_BACKUP_TRIGGERED, Sortable: Yes, Search: Yes
- Column Value: SUCCESSFULL_BACKUP_FOR_LAST_10_DAYS, Column Index: SUCCESSFULL_BACKUP_FOR_LAST_10_DAYS, Sortable: Yes, Search: Yes
- Column Value: PROBENAME, Column Index: PROBENAME, Sortable: Yes, Search: Yes

**範例回應** (HTTP 200)

```json
{
    "rows": [
        {
            "COMPLIANCE_STATUS": "VIOLATION",
            "IPADDRESS": "10.5.X.X",
            "IS_BACKUP_MISSING": "Yes",
            "LATEST_CONFIGURATION_SAVED_AT": "Nov 03, 2026 14:14 PM",
            "LAST_BACKUP_MESSAGE": "Backup operation executed successfully",
            "MANAGED_STATUS": "Yes",
            "IS_LAST_BACKUP_SUCCESS": "SUCCESS",
            "LAST_SUCCESSFUL_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "SUCCESSFULL_BACKUP_FOR_LAST_10_DAYS": "Yes",
            "LAST_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "HOSTNAME": "10.5.X.X",
            "NUMBER_OF_DAYS_SINCE_NEW_BACKUP_SAVED": 6,
            "FILE_TYPE": "Running",
            "RESOURCEID": 1205,
            "NUMBER_OF_DAYS_SINCE_LAST_BACKUP_TRIGGERED": 6
        },
        {
            "COMPLIANCE_STATUS": "VIOLATION",
            "IPADDRESS": "10.5.X.X",
            "IS_BACKUP_MISSING": "Yes",
            "LATEST_CONFIGURATION_SAVED_AT": "Nov 03, 2026 14:14 PM",
            "LAST_BACKUP_MESSAGE": "Backup operation executed successfully",
            "MANAGED_STATUS": "Yes",
            "IS_LAST_BACKUP_SUCCESS": "SUCCESS",
            "LAST_SUCCESSFUL_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "SUCCESSFULL_BACKUP_FOR_LAST_10_DAYS": "Yes",
            "LAST_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "HOSTNAME": "10.5.X.X",
            "NUMBER_OF_DAYS_SINCE_NEW_BACKUP_SAVED": 6,
            "FILE_TYPE": "Running",
            "RESOURCEID": 1207,
            "NUMBER_OF_DAYS_SINCE_LAST_BACKUP_TRIGGERED": 6
        },
        {
            "COMPLIANCE_STATUS": "VIOLATION",
            "IPADDRESS": "10.5.X.X",
            "IS_BACKUP_MISSING": "Yes",
            "LATEST_CONFIGURATION_SAVED_AT": "Nov 03, 2026 14:14 PM",
            "LAST_BACKUP_MESSAGE": "Backup operation executed successfully",
            "MANAGED_STATUS": "Yes",
            "IS_LAST_BACKUP_SUCCESS": "SUCCESS",
            "LAST_SUCCESSFUL_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "SUCCESSFULL_BACKUP_FOR_LAST_10_DAYS": "Yes",
            "LAST_BACKUP_EXECUTED_ON": "Nov 03, 2026 14:14 PM",
            "HOSTNAME": "10.5.X.X",
            "NUMBER_OF_DAYS_SINCE_NEW_BACKUP_SAVED": 6,
            "FILE_TYPE": "Running",
            "RESOURCEID": 1206,
            "NUMBER_OF_DAYS_SINCE_LAST_BACKUP_TRIGGERED": 6
        },
        {
            "COMPLIANCE_STATUS": "VIOLATION",
            "IPADDRESS": "10.5.X.X",
            "IS_BACKUP_MISSING": "Yes",
            "LATEST_CONFIGURATION_SAVED_AT": "Nov 03, 2026 14:14 PM",
            "LAST_BACKUP_MESSAGE": "Backup operation executed successfully",
            "MANAGED_STATUS": "Yes",
... (截斷，完整共 123 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
