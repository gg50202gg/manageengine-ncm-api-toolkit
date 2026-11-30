# ManageEngine NCM REST API — URL 清單

來源：https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html （共 15 個分類頁、492 個 API 文件段落，抓取日期 2026-11-30）

- 預設 Base URL：`http://localhost:8060`（Client 分類範例為 `https://localhost:8066`）
- 認證：query 參數 `apiKey`
- Rate limit：100 requests / 分鐘
- 共用錯誤碼：https://www.manageengine.com/network-monitoring/help/common-json-errors.html

## 分類頁

- [Device](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html) — 58 個 API
- [Backup](https://www.manageengine.com/network-configuration-manager/help/restapi/backup.html) — 3 個 API
- [Change Management](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html) — 17 個 API
- [Client](https://www.manageengine.com/network-configuration-manager/help/restapi/client.html) — 1 個 API
- [Compliance](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html) — 89 個 API
- [Config](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html) — 19 個 API
- [Configlets](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html) — 27 個 API
- [Controllers](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html) — 7 個 API
- [Dashboard](https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html) — 3 個 API
- [Enterprise](https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html) — 2 個 API
- [EOL](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html) — 14 個 API
- [PAM](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html) — 15 個 API
- [Reports](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html) — 141 個 API
- [Settings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html) — 76 個 API
- [Tags](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html) — 20 個 API

## Device

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get Unmanaged Devices | GET | `/api/json/v2/ncmdevice/getUnManagedDevices` | [#getunmanageddevices](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getunmanageddevices) |
| 2 | List All Devices ⚠️Deprecated | GET | `/api/json/ncmdevice/listAllDevices` | [#listalldevices](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listalldevices) |
| 3 | List All Devices V2 | GET | `/api/json/v2/ncmdevice/listAllDevices` | [#listalldevicesv2](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listalldevicesv2) |
| 4 | Device Summary | GET | `/api/json/ncmdevice/devSummary` | [#devicesummary](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicesummary) |
| 5 | Get Device Summary For ResourceID | GET | `/api/json/ncmdevice/getDevSummaryforResId` | [#getdevicesummaryforresourceid](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesummaryforresourceid) |
| 6 | Update Device System Information | POST | `/api/json/ncmdevice/updateDevSysInfo` | [#updatedevicesysteminformation](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicesysteminformation) |
| 7 | Get Device Configlets History | GET | `/api/json/ncmdevice/getDevConfiglets` | [#getdeviceconfigletshistory](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceconfigletshistory) |
| 8 | Get Device Security Report | POST | `/api/json/ncmdevice/getDevReport` | [#getdevicesecurityreport](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesecurityreport) |
| 9 | Add Device Group | POST | `/api/json/ncmdevice/addDeviceGroup` | [#adddevicegroup](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#adddevicegroup) |
| 10 | Update Device Group | POST | `/api/json/ncmdevice/addDeviceGroup` | [#updatedevicegroup](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicegroup) |
| 11 | Get Device Group List | GET | `/api/json/ncmdevice/getDeviceGroupsList` | [#getdevicegrouplist](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicegrouplist) |
| 12 | List Device Group Details | GET | `/api/json/ncmdevice/listDeviceGroupDetails` | [#listdevicegroupdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listdevicegroupdetails) |
| 13 | BackUp Status | GET | `/api/json/ncmdevice/backupStatus` | [#backupstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#backupstatus) |
| 14 | Manage Device | POST | `/api/json/ncmdevice/manage` | [#managedevice](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#managedevice) |
| 15 | Unmanage Device | POST | `/api/json/ncmdevice/unmanage` | [#unmanagedevice](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#unmanagedevice) |
| 16 | EOL Data Not Available | GET | `/api/json/ncmdevice/eolDataNotAvailable` | [#eoldatanotavailable](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eoldatanotavailable) |
| 17 | EOL Devices | GET | `/api/json/ncmdevice/eolDevices` | [#eoldevices](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eoldevices) |
| 18 | EOL Announced Devices | GET | `/api/json/ncmdevice/eolAnnouncedDevices` | [#eolannounceddevices](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#eolannounceddevices) |
| 19 | Update DNS | POST | `/api/json/ncmdevice/updateDNS` | [#updatedns](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedns) |
| 20 | Device Group Add Prerender | GET | `/api/json/ncmdevice/deviceGroupEditPreRender` | [#devicegroupaddprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupaddprerender) |
| 21 | Device Group Edit Prerender | GET | `/api/json/ncmdevice/deviceGroupEditPreRender` | [#devicegroupeditprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupeditprerender) |
| 22 | Is Private Device Group | GET | `/api/json/ncmdevice/isPrivateDeviceGroup` | [#isprivatedevicegroup](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isprivatedevicegroup) |
| 23 | Get Resources For Groups | GET | `/api/json/ncmdevice/getResourcesForGroups` | [#getresourcesforgroups](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresourcesforgroups) |
| 24 | Get Cisco Inventory | GET | `/api/json/ncmdevice/getCiscoInventory` | [#getciscoinventory](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getciscoinventory) |
| 25 | Upload Configuration Devices Prerender | GET | `/api/json/ncmdevice/uploadConfigDevicesPrerender` | [#uploadconfigurationdevicesprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevicesprerender) |
| 26 | Upload Configuration Devices ⚠️Deprecated | POST | `/api/json/ncmdevice/uploadConfigDevices` | [#uploadconfigurationdevices](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevices) |
| 27 | Upload Configuration Prerender By DraftID | GET | `/api/json/ncmdevice/uploadConfigPreRenders` | [#uploadconfigurationprerenderbydraftid](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbydraftid) |
| 28 | Upload Configuration Prerender By VersionID | GET | `/api/json/ncmdevice/uploadConfigPreRenders` | [#uploadconfigurationprerenderbyversionid](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbyversionid) |
| 29 | Device Templates | GET | `/api/json/v2/ncmdevice/deviceTemplates` | [#devicetemplates](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicetemplates) |
| 30 | Multi Configuration Templates | GET | `/api/json/v2/ncmdevice/multiConfigTemplates` | [#multiconfigurationtemplates](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#multiconfigurationtemplates) |
| 31 | Shared Device Templates | GET | `/api/json/ncmdevice/sharedDeviceTemplates` | [#shareddevicetemplates](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#shareddevicetemplates) |
| 32 | Is IPAddress Available | GET | `/api/json/ncmdevice/isIPAvailable` | [#isipaddressavailable](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isipaddressavailable) |
| 33 | Configuration Conflicts | GET | `/api/json/ncmdevice/configConflicts` | [#configurationconflicts](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationconflicts) |
| 34 | Configuration No Conflicts | GET | `/api/json/ncmdevice/configNoConflicts` | [#configurationnoconflicts](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationnoconflicts) |
| 35 | Configuration Not Backed Up | GET | `/api/json/ncmdevice/configNotBackedUp` | [#configurationnotbackedup](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#configurationnotbackedup) |
| 36 | Get Resources | GET | `/api/json/ncmdevice/getResources` | [#getresources](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresources) |
| 37 | Get Configuration Contents | GET | `/api/json/ncmdevice/getConfigContents` | [#getconfigurationcontents](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationcontents) |
| 38 | Get Configuration File Types | GET | `/api/json/ncmdevice/getConfigFileTypes` | [#getconfigurationfiletypes](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationfiletypes) |
| 39 | Get NCM Devices List | GET | `/api/json/ncmdevice/getNCMDevicesList` | [#getncmdeviceslist](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmdeviceslist) |
| 40 | Baseline Running Conflict | GET | `/api/json/ncmdevice/baseRunningConflict` | [#baselinerunningconflict](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#baselinerunningconflict) |
| 41 | Baseline Running No Conflict | GET | `/api/json/ncmdevice/baseRunningNoConflict` | [#baselinerunningnoconflict](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#baselinerunningnoconflict) |
| 42 | Update Host Using SNMP | POST | `/api/json/ncmdevice/updateHostUsingSNMP` | [#updatehostusingsnmp](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatehostusingsnmp) |
| 43 | Sync Hostname From OPM | POST | `"http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM` | [#synchostnamefromopm](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#synchostnamefromopm) |
| 44 | Update NCM Interface Details | POST | `/api/json/ncmdevice/updateNCMInterfaceDetails` | [#updatencminterfacedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatencminterfacedetails) |
| 45 | Discover VLAN Details | POST | `/api/json/ncmdevice/discoverVlanDetails` | [#discovervlandetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#discovervlandetails) |
| 46 | Get Device VLAN Details | GET | `/api/json/ncmdevice/getDevVlanDetails` | [#getdevicevlandetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicevlandetails) |
| 47 | Get Interface VLAN Last Change Details | GET | `/api/json/ncmdevice/getIntfVlanLastChangeDetails` | [#getinterfacevlanlastchangedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getinterfacevlanlastchangedetails) |
| 48 | Get Device Interfaces | GET | `/api/json/ncmdevice/getV2DevInterfaces` | [#getdeviceinterfaces](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceinterfaces) |
| 49 | Get NCM Non Inventory Devices From OPM | GET | `/api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm` | [#getncmnoninventorydevicesfromopm](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmnoninventorydevicesfromopm) |
| 50 | Handle RMM Shortfall | POST | `/api/json/ncmdevice/handleRMMShortfall` | [#handlermmshortfall](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#handlermmshortfall) |
| 51 | Get Device Count | GET | `/api/json/ncmdevice/getDeviceCount` | [#getdevicecount](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicecount) |
| 52 | Delete Device | POST | `/api/json/ncmdevice/deleteDevice` | [#deletedevice](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#deletedevice) |
| 53 | Get Aruba Power Supply Details | GET | `/api/json/ncmdevice/getArubaPowerSupplyDetails` | [#getarubapowersupplydetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubapowersupplydetails) |
| 54 | Get Aruba Module Details | GET | `/api/json/ncmdevice/getArubaModuleDetails` | [#getarubamoduledetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubamoduledetails) |
| 55 | Get Aruba Stack Info Details | GET | `/api/json/ncmdevice/getArubaCXStackInfo` | [#getarubastackinfodetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackinfodetails) |
| 56 | Get Aruba Stack Member Details | GET | `/api/json/ncmdevice/getArubaCXStackMemberDetails` | [#getarubastackmemberdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackmemberdetails) |
| 57 | Get Aruba Transceiver Details | GET | `/api/json/ncmdevice/getArubaTransceiverDetails` | [#getarubatransceiverdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubatransceiverdetails) |
| 58 | Get Aruba Inventory Details | GET | `/api/json/ncmdevice/getArubaInventoryDetails` | [#getarubainventorydetails](https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubainventorydetails) |

## Backup

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get Backup Operation History | GET | `/api/json/ncmbackup/getBackupsList` | [#getbackupoperationhistory](https://www.manageengine.com/network-configuration-manager/help/restapi/backup.html#getbackupoperationhistory) |
| 2 | Get Recent Backup Operation History | GET | `/api/json/ncmbackup/getLastBackupsList` | [#getrecentbackupoperationhistory](https://www.manageengine.com/network-configuration-manager/help/restapi/backup.html#getrecentbackupoperationhistory) |
| 3 | Execute Backup | POST | `/api/json/ncmbackup/exeBackup` | [#executebackup](https://www.manageengine.com/network-configuration-manager/help/restapi/backup.html#executebackup) |

## Change Management

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get Change Management Template Details | GET | `/api/json/ncmchange/getNotificationActionDetails` | [#getchangemanagementtemplatedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementtemplatedetails) |
| 2 | List All Change Management Template | GET | `/api/json/ncmchange/getNotificationActionList` | [#listallchangemanagementtemplate](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#listallchangemanagementtemplate) |
| 3 | Add BackUp Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addbackupchangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addbackupchangemanagementprofile) |
| 4 | Add Configlets Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addconfigletschangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addconfigletschangemanagementprofile) |
| 5 | Add Compliance Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addcompliancechangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addcompliancechangemanagementprofile) |
| 6 | Add FirmwareVulnerability Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addfirmwarevulnerabilitychangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addfirmwarevulnerabilitychangemanagementprofile) |
| 7 | Add ConfigChange Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addconfigchangechangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addconfigchangechangemanagementprofile) |
| 8 | Add Startup Conflict Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addstartupconflictchangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addstartupconflictchangemanagementprofile) |
| 9 | Add BaseLine Conflict Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addbaselineconflictchangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addbaselineconflictchangemanagementprofile) |
| 10 | Add Approval Request Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addapprovalrequestchangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addapprovalrequestchangemanagementprofile) |
| 11 | Add EOL EOS Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | [#addeoleoschangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addeoleoschangemanagementprofile) |
| 12 | Delete Change Management Profile | POST | `/api/json/ncmchange/deleteNotificationRule` | [#deletechangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementprofile) |
| 13 | Get Change management Profile Details | GET | `/api/json/ncmchange/getNotificationRuleDetails` | [#getchangemanagementprofiledetails](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementprofiledetails) |
| 14 | Get Change Management Profile List | GET | `/api/json/ncmchange/getNotificationRuleList` | [#getchangemanagementprofilelist](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementprofilelist) |
| 15 | Toggle Change Management Profile | POST | `/api/json/ncmchange/toggleNotificationRuleStatus` | [#togglechangemanagementprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#togglechangemanagementprofile) |
| 16 | Delete Change Management Template | POST | `/api/json/ncmchange/deleteNotificationAction` | [#deletechangemanagementtemplate](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementtemplate) |
| 17 | Get Change Management Audit Report | GET | `/api/json/ncmchange/getNotificationRuleAudit` | [#getchangemanagementauditreport](https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementauditreport) |

## Client

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get Api Client Grid | GET | `/api/json/ncmclient/getApiClientGrid` | [#getapiclientgrid](https://www.manageengine.com/network-configuration-manager/help/restapi/client.html#getapiclientgrid) |

## Compliance

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Run Compliance Check | POST | `/api/json/v2/ncmcompliance/exeComplianceCheck` | [#runcompliancecheck](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#runcompliancecheck) |
| 2 | Get List of Compliance Rules | GET | `/api/json/ncmcompliance/getCmpRules` | [#getlistofcompliancerules](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getlistofcompliancerules) |
| 3 | Get All Compliance Rules V2 | GET | `/api/json/v2/ncmcompliance/getCmpRules` | [#getallcompliancerulesv2](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancerulesv2) |
| 4 | Get All of Compliance Rule Groups | GET | `/api/json/ncmcompliance/getComplianceGroups` | [#getallofcompliancerulegroups](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallofcompliancerulegroups) |
| 5 | Get All Compliance Rule Groups V2 | GET | `/api/json/v2/ncmcompliance/getComplianceGroups` | [#getallcompliancerulegroupsv2](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancerulegroupsv2) |
| 6 | Get Compliance Tree JSON Data | GET | `/api/json/ncmcompliance/getCompTreeData` | [#getcompliancetreejsondata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancetreejsondata) |
| 7 | Get Policy Group Metadata | GET | `/api/json/ncmcompliance/getPolicyGroupMetaData` | [#getpolicygroupmetadata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicygroupmetadata) |
| 8 | Get Policy Metadata | GET | `/api/json/ncmcompliance/getPolicyMetaData` | [#getpolicymetadata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicymetadata) |
| 9 | Get Rule Group Metadata | GET | `/api/json/ncmcompliance/getRuleGroupMetaData` | [#getrulegroupmetadata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupmetadata) |
| 10 | Get Rule Metadata | GET | `/api/json/ncmcompliance/getRuleMetaData` | [#getrulemetadata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulemetadata) |
| 11 | Get All Command Template Names | GET | `/api/json/ncmcompliance/getCommandTemplates` | [#getallcommandtemplatenames](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcommandtemplatenames) |
| 12 | Get All Global Variables | GET | `/api/json/ncmcompliance/getGlobalVariables` | [#getallglobalvariables](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallglobalvariables) |
| 13 | Get Adhoc Result For Rules | GET | `/api/json/ncmcompliance/getAdhocRulesList` | [#getadhocresultforrules](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getadhocresultforrules) |
| 14 | Get All Compliance Policy Names | GET | `/api/json/ncmcompliance/getAllPolicyNames` | [#getallcompliancepolicynames](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancepolicynames) |
| 15 | Get Complete Rule Result Details | GET | `/api/json/ncmcompliance/getRuleResult` | [#getcompleteruleresultdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompleteruleresultdetails) |
| 16 | Get Command Execution Output | GET | `/api/json/ncmcompliance/getRuleCommandOutputResult` | [#getcommandexecutionoutput](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandexecutionoutput) |
| 17 | Get Command Template Details | GET | `/api/json/ncmcompliance/getCommandTemplateDetails` | [#getcommandtemplatedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandtemplatedetails) |
| 18 | Get Compliance Details | GET | `/api/json/ncmcompliance/getComplianceDetails` | [#getcompliancedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancedetails) |
| 19 | Get Policy Compliance Metadata V2 | GET | `/api/json/v2/ncmcompliance/getComplianceDetails` | [#getpolicycompliancemetadatav2](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicycompliancemetadatav2) |
| 20 | Get Policies of a Policy Standard | GET | `/api/json/ncmcompliance/getCompliancePoliciesList` | [#getpoliciesofapolicystandard](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpoliciesofapolicystandard) |
| 21 | Get Policy Column Model | GET | `/api/json/ncmcompliance/getColModelForPolicy` | [#getpolicycolumnmodel](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicycolumnmodel) |
| 22 | Get Policy Result Data | GET | `/api/json/ncmcompliance/getCompliancePolicyResult` | [#getpolicyresultdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicyresultdata) |
| 23 | Get Rule Group Column Model | GET | `/api/json/ncmcompliance/getColModelForRuleGroup` | [#getrulegroupcolumnmodel](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupcolumnmodel) |
| 24 | Get Rule Group Result Data | GET | `/api/json/ncmcompliance/getComplianceRuleGroupResult` | [#getrulegroupresultdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupresultdata) |
| 25 | Get Compliance Rule Result | GET | `/api/json/ncmcompliance/getComplianceRuleResult` | [#getcomplianceruleresult](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcomplianceruleresult) |
| 26 | Mark or Unmark a Policy as Favourite | POST | `/api/json/ncmcompliance/addRemovePolicyAsFavourite` | [#markorunmarkapolicyasfavourite](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#markorunmarkapolicyasfavourite) |
| 27 | Get Rule Compliance Details | GET | `/api/json/ncmcompliance/getRuleCompliances` | [#getrulecompliancedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetails) |
| 28 | Get Rule Compliance Details V2 | GET | `/api/json/v2/ncmcompliance/getRuleCompliances` | [#getrulecompliancedetailsv2](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetailsv2) |
| 29 | Export a Policy as XML | POST | `/api/json/ncmcompliance/exportPolicy` | [#exportapolicyasxml](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportapolicyasxml) |
| 30 | Export Rule Groups as XML | POST | `/api/json/ncmcompliance/exportRuleGroup` | [#exportrulegroupsasxml](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportrulegroupsasxml) |
| 31 | Export Rules as XML | POST | `/api/json/ncmcompliance/exportRule` | [#exportrulesasxml](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportrulesasxml) |
| 32 | Update Rule Compliance Status | POST | `/api/json/ncmcompliance/updateRuleComplianceStatus` | [#updaterulecompliancestatus](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updaterulecompliancestatus) |
| 33 | Enable a Policy or Rule Group or Rule | POST | `/api/json/ncmcompliance/enableDisableComplianceEntity` | [#enableapolicyorrulegrouporrule](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#enableapolicyorrulegrouporrule) |
| 34 | Disable a Policy or Rule Group or Rule | POST | `/api/json/ncmcompliance/enableDisableComplianceEntity` | [#disableapolicyorrulegrouporrule](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#disableapolicyorrulegrouporrule) |
| 35 | Get Compliance Popup Table | GET | `/api/json/v2/ncmcompliance/getCompliancePopupTable` | [#getcompliancepopuptable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancepopuptable) |
| 36 | Get Rule Prerender Data | GET | `/api/json/v2/ncmcompliance/getRulePreRenders` | [#getruleprerenderdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleprerenderdata) |
| 37 | Get Rule Group Associations | GET | `/api/json/ncmcompliance/getRuleGroupAssociation` | [#getrulegroupassociations](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupassociations) |
| 38 | Get Rule Associations | GET | `/api/json/ncmcompliance/getRuleAssociation` | [#getruleassociations](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleassociations) |
| 39 | Update Rule Group Associations | POST | `/api/json/ncmcompliance/ruleGroupAssociation` | [#updaterulegroupassociations](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updaterulegroupassociations) |
| 40 | Update Rule Associations | POST | `/api/json/ncmcompliance/ruleAssociation` | [#updateruleassociations](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updateruleassociations) |
| 41 | Get Unassociated Policies List | GET | `/api/json/v2/ncmcompliance/getComplianceList` | [#getunassociatedpolicieslist](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getunassociatedpolicieslist) |
| 42 | Get List of Compliance Rule Groups v1 | GET | `/api/json/ncmcompliance/getComplianceGroups` | [#getlistofcompliancerulegroupsv1](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getlistofcompliancerulegroupsv1) |
| 43 | Get Compliance Details v1 | GET | `/api/json/ncmcompliance/getComplianceDetails` | [#getcompliancedetailsv1](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancedetailsv1) |
| 44 | Get Rule Compliance Details v1 | GET | `/api/json/ncmcompliance/getRuleCompliances` | [#getrulecompliancedetailsv1](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetailsv1) |
| 45 | Associate Policies | POST | `/api/json/v2/ncmcompliance/exeAssociatePolicies` | [#associatepolicies](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepolicies) |
| 46 | Associate Policies and Run Compliance Check | POST | `/api/json/v2/ncmcompliance/exeAssociatePolicies` | [#associatepoliciesandruncompliancecheck](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepoliciesandruncompliancecheck) |
| 47 | Add Rule Group Prerender Data | GET | `/api/json/v2/ncmcompliance/getRuleGroupPreRenders` | [#addrulegroupprerenderdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#addrulegroupprerenderdata) |
| 48 | Edit Rule Group Prerender Data | GET | `/api/json/v2/ncmcompliance/getRuleGroupPreRenders` | [#editrulegroupprerenderdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editrulegroupprerenderdata) |
| 49 | Edit Policy Prerender Data | GET | `/api/json/v2/ncmcompliance/getPolicyPreRenders` | [#editpolicyprerenderdata](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editpolicyprerenderdata) |
| 50 | Add Policy Prerender Details | GET | `/api/json/v2/ncmcompliance/getPolicyPreRenders` | [#addpolicyprerenderdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#addpolicyprerenderdetails) |
| 51 | Get Resource Policy Information | GET | `/api/json/ncmcompliance/getResPolicyInfo` | [#getresourcepolicyinformation](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getresourcepolicyinformation) |
| 52 | Get Central Policies List | GET | `/api/json/ncmcompliance/getCentralComplianceList` | [#getcentralpolicieslist](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcentralpolicieslist) |
| 53 | Get Compliance Policy Violations | GET | `/api/json/ncmcompliance/getCompliancePolicyViolations` | [#getcompliancepolicyviolations](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancepolicyviolations) |
| 54 | Get FV Grid Severity Count | GET | `/api/json/ncmcompliance/getFirmwareVulnerabilityGridSeverityCount` | [#getfvgridseveritycount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvgridseveritycount) |
| 55 | Get FV Details | GET | `/api/json/ncmcompliance/getFirmVulnDetails` | [#getfvdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdetails) |
| 56 | Get NCM FV List All Sub Grid | GET | `/api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid` | [#getncmfvlistallsubgrid](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getncmfvlistallsubgrid) |
| 57 | Get FV Last Update Details | GET | `/api/json/ncmcompliance/getFVLastUpdatedDetails` | [#getfvlastupdatedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlastupdatedetails) |
| 58 | Save FV Cve State Values | POST | `/api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues` | [#savefvcvestatevalues](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savefvcvestatevalues) |
| 59 | Get Cve Details For FV Cve Search Tool | GET | `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool` | [#getcvedetailsforfvcvesearchtool](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfvcvesearchtool) |
| 60 | Stop Cve Search Tool | GET | `/api/json/ncmcompliance/stopCveSearchTool` | [#stopcvesearchtool](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#stopcvesearchtool) |
| 61 | Get Cve Grid Details For Search | GET | `/api/json/ncmcompliance/getCveGridDetailsForSearchTool` | [#getcvegriddetailsforsearch](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvegriddetailsforsearch) |
| 62 | Get FV Dashboard Table | GET | `/api/json/ncmcompliance/getFirmwareVulnerabilityDashBoardTable` | [#getfvdashboardtable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdashboardtable) |
| 63 | Get FV Grid | GET | `/api/json/ncmcompliance/getFirmVulnGrid` | [#getfvgrid](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvgrid) |
| 64 | Get Snap Shot FV Details | GET | `/api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails` | [#getsnapshotfvdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getsnapshotfvdetails) |
| 65 | Get Cve Details For FV | GET | `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability` | [#getcvedetailsforfv](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfv) |
| 66 | Get Cve Affected Device Details | GET | `/api/json/ncmcompliance/getCveAffectedDeviceDetails` | [#getcveaffecteddevicedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcveaffecteddevicedetails) |
| 67 | Start FV Sync Process | POST | `/api/json/ncmcompliance/startFirmwareVulDataSyncProcess` | [#startfvsyncprocess](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#startfvsyncprocess) |
| 68 | Set FV Periodic Update Time | POST | `/api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime` | [#setfvperiodicupdatetime](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#setfvperiodicupdatetime) |
| 69 | Save Comment Val Cve Details | POST | `/api/json/ncmcompliance/saveCommentValCveDetails` | [#savecommentvalcvedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savecommentvalcvedetails) |
| 70 | Get FV Device Report Table | GET | `/api/json/ncmcompliance/getFirmVulDeviceReportTable` | [#getfvdevicereporttable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicereporttable) |
| 71 | Get FV Version Dash Table | GET | `/api/json/ncmcompliance/getFirmVulVersionDashTable` | [#getfvversiondashtable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversiondashtable) |
| 72 | Get FV Cve Severity Status | GET | `/api/json/ncmcompliance/getFirmVulCveSeverityStatus` | [#getfvcveseveritystatus](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvcveseveritystatus) |
| 73 | Get FV Device Severity Status | GET | `/api/json/ncmcompliance/getFirmVulDeviceSeverityStatus` | [#getfvdeviceseveritystatus](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdeviceseveritystatus) |
| 74 | Get FV Version Severity Status | GET | `/api/json/ncmcompliance/getFirmVulVersionSeverityStatus` | [#getfvversionseveritystatus](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversionseveritystatus) |
| 75 | Get FV Dash Data Count | GET | `/api/json/ncmcompliance/getFirmVulDashDataCount` | [#getfvdashdatacount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdashdatacount) |
| 76 | Get FV HV Device Dash Table | GET | `/api/json/ncmcompliance/getFirmVulHighVulDeviceDashTable` | [#getfvhvdevicedashtable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvhvdevicedashtable) |
| 77 | Get FV Discover Dash Wid Get Count | GET | `/api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount` | [#getfvdiscoverdashwidgetcount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdiscoverdashwidgetcount) |
| 78 | Request FV Data Update | POST | `/api/json/ncmcompliance/requestFirmVulDataUpdate` | [#requestfvdataupdate](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#requestfvdataupdate) |
| 79 | Get FV Exposed Devices List | GET | `/api/json/ncmcompliance/getFirmVulnExposedDevicesList` | [#getfvexposeddeviceslist](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddeviceslist) |
| 80 | Get FV Exposed Device Vul | GET | `/api/json/ncmcompliance/getFirmVulExposedDeviceVul` | [#getfvexposeddevicevul](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddevicevul) |
| 81 | Get FV Version Sub Table | GET | `/api/json/ncmcompliance/getFirmVulVersionSubTable` | [#getfvversionsubtable](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversionsubtable) |
| 82 | Get FV Exposed Device Dash Count | GET | `/api/json/ncmcompliance/getFirmVulnExposedDeviceDashCount` | [#getfvexposeddevicedashcount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvexposeddevicedashcount) |
| 83 | Get FV Version Dist Dash Count | GET | `/api/json/ncmcompliance/getFirmVulnVersionDistDashCount` | [#getfvversiondistdashcount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversiondistdashcount) |
| 84 | Get FV Device With Patches Count | GET | `/api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount` | [#getfvdevicewithpatchescount](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicewithpatchescount) |
| 85 | Get FV Patches List | GET | `/api/json/ncmcompliance/getFirmVulnPatchesList` | [#getfvpatcheslist](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvpatcheslist) |
| 86 | Get FV Device Patches | GET | `/api/json/ncmcompliance/getFirmVulnDevicePatches` | [#getfvdevicepatches](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicepatches) |
| 87 | Get Patch Tree Details | GET | `/api/json/ncmcompliance/getPatchTreeDetails` | [#getpatchtreedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpatchtreedetails) |
| 88 | Get FV Latest Patch Details | GET | `/api/json/ncmcompliance/getVulnLatestPatchDetails` | [#getfvlatestpatchdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlatestpatchdetails) |
| 89 | Get FV Patch Cve Details | GET | `/api/json/ncmcompliance/getVulnPatchCveDetails` | [#getfvpatchcvedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvpatchcvedetails) |

## Config

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | List All Configurations | GET | `/api/json/ncmconfig/listAllConfigs` | [#listallconfigurations](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#listallconfigurations) |
| 2 | Get Device Changes | GET | `/api/json/v2/ncmconfig/getDevChanges` | [#getdevicechanges](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdevicechanges) |
| 3 | Get Current Configuration Files | GET | `/api/json/ncmconfig/getCurrentConfigFiles` | [#getcurrentconfigurationfiles](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getcurrentconfigurationfiles) |
| 4 | Get Conflict Difference Details | GET | `/api/json/ncmconfig/getConflictDiffdetails` | [#getconflictdifferencedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconflictdifferencedetails) |
| 5 | Get Latest StartupRunning Version | GET | `/api/json/ncmconfig/getStartupRunningVersion` | [#getlateststartuprunningversion](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getlateststartuprunningversion) |
| 6 | Get Configuration File Summary | GET | `/api/json/ncmconfig/getConfigFileSummary` | [#getconfigurationfilesummary](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfilesummary) |
| 7 | Get Configuration File Details | GET | `/api/json/ncmconfig/getConfigFileDetails` | [#getconfigurationfiledetails](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfiledetails) |
| 8 | Execute Configuration Sync Action | POST | `/api/json/ncmconfig/exeConfigSyncAction` | [#executeconfigurationsyncaction](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#executeconfigurationsyncaction) |
| 9 | Add New Draft | POST | `/api/json/ncmconfig/exeNewDraft` | [#addnewdraft](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#addnewdraft) |
| 10 | Delete Draft | POST | `/api/json/ncmconfig/deleteDraft` | [#deletedraft](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#deletedraft) |
| 11 | Get Version Details | GET | `/api/json/ncmconfig/getVersionDetails` | [#getversiondetails](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getversiondetails) |
| 12 | Authorize Unauthorize a Configuration Version | POST | `/api/json/ncmconfig/exeAuthorize` | [#authorizeunauthorizeaconfigurationversion](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#authorizeunauthorizeaconfigurationversion) |
| 13 | Set a Config Version as Baseline | POST | `/api/json/ncmconfig/exeSetasBaseLine` | [#setaconfigversionasbaseline](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#setaconfigversionasbaseline) |
| 14 | Get Device Drafts | GET | `/api/json/ncmconfig/getDevDrafts` | [#getdevicedrafts](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdevicedrafts) |
| 15 | Get All Drafts | GET | `/api/json/ncmconfig/getAllDrafts` | [#getalldrafts](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getalldrafts) |
| 16 | Get Draft Details | GET | `/api/json/ncmconfig/getDraftDetails` | [#getdraftdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdraftdetails) |
| 17 | Get the configuration diff details with previous version and baseline version | GET | `/api/json/ncmconfig/getConfigFileVersionDiff` | [#gettheconfigurationdiffdetailswithpreviousversionandbaselineversion](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#gettheconfigurationdiffdetailswithpreviousversionandbaselineversion) |
| 18 | Get only the config version details | GET | `/api/json/ncmconfig/getConfigVersionDetailsOnly` | [#getonlytheconfigversiondetails](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigversiondetails) |
| 19 | Get only the configuration content | GET | `/api/json/ncmconfig/getConfigFileContentOnly` | [#getonlytheconfigurationcontent](https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigurationcontent) |

## Configlets

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | List Configlet Groups | GET | `/api/json/ncmconfiglets/listConfigletGroup` | [#listconfigletgroups](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listconfigletgroups) |
| 2 | Get a Configlet Details | GET | `/api/json/ncmconfiglets/configletGroupPrereder` | [#getaconfigletdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getaconfigletdetails) |
| 3 | List Configlets Associated with Group | GET | `/api/json/ncmconfiglets/listConfigletsOfGroup` | [#listconfigletsassociatedwithgroup](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listconfigletsassociatedwithgroup) |
| 4 | Add Configlet Group | POST | `/api/json/ncmconfiglets/addConfigletGroup` | [#addconfigletgroup](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addconfigletgroup) |
| 5 | Edit Configlet Group | POST | `/api/json/ncmconfiglets/editConfigletGroup` | [#editconfigletgroup](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#editconfigletgroup) |
| 6 | Delete Configlet Group | POST | `/api/json/ncmconfiglets/deleteConfigletGroup` | [#deleteconfigletgroup](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletgroup) |
| 7 | Create Configlet Regex | POST | `/api/json/ncmconfiglets/addNCMRegex` | [#createconfigletregex](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#createconfigletregex) |
| 8 | Update Configlet Regex | POST | `/api/json/ncmconfiglets/addNCMRegex` | [#updateconfigletregex](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#updateconfigletregex) |
| 9 | Delete Configlet Regexes | POST | `/api/json/ncmconfiglets/deleteNCMRegex` | [#deleteconfigletregexes](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletregexes) |
| 10 | Get Configlet Regex Details | GET | `/api/json/ncmconfiglets/ncmRegexPrerender` | [#getconfigletregexdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletregexdetails) |
| 11 | List All Configlet Regexes | GET | `/api/json/ncmconfiglets/listAllNCMRegex` | [#listallconfigletregexes](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listallconfigletregexes) |
| 12 | Add Programmable Configlet | POST | `/api/json/ncmconfiglets/addProConfiglets` | [#addprogrammableconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addprogrammableconfiglet) |
| 13 | Update Programmable Configlet | POST | `/api/json/ncmconfiglets/addProConfiglets` | [#updateprogrammableconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#updateprogrammableconfiglet) |
| 14 | List Programmable Configlet | GET | `/api/json/ncmconfiglets/listProConfiglets` | [#listprogrammableconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#listprogrammableconfiglet) |
| 15 | Get Configlet Variables | POST | `/api/json/ncmconfiglets/getConfigletVariables` | [#getconfigletvariables](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletvariables) |
| 16 | Programmable Configlet Execution Details | GET | `/api/json/ncmconfiglets/proConfigletsExecutionPrerender` | [#programmableconfigletexecutiondetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#programmableconfigletexecutiondetails) |
| 17 | Get REST API Credentials | POST | `/api/json/ncmconfiglets/getRestAPICredentials` | [#getrestapicredentials](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestapicredentials) |
| 18 | Get All REST Templates | GET | `/api/json/ncmconfiglets/getAllRESTTemplates` | [#getallresttemplates](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getallresttemplates) |
| 19 | Get TEST Template Details | GET | `/api/json/ncmconfiglets/getRESTTemplateDetails` | [#gettesttemplatedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#gettesttemplatedetails) |
| 20 | Get All REST Configlets | GET | `/api/json/ncmconfiglets/getAllRESTOperations` | [#getallrestconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getallrestconfiglets) |
| 21 | Get REST Configlet Details | GET | `/api/json/ncmconfiglets/getRESTConfigletDetails` | [#getrestconfigletdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestconfigletdetails) |
| 22 | Execute REST API | POST | `/api/json/ncmconfiglets/execAPI` | [#executerestapi](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapi) |
| 23 | Execute REST Api and Get Result | POST | `/api/json/ncmconfiglets/execAPIAndGetResult` | [#executerestapiandgetresult](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapiandgetresult) |
| 24 | Get REST Object List from a device | POST | `/api/json/ncmconfiglets/getMKeyObjectList` | [#getrestobjectlistfromadevice](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestobjectlistfromadevice) |
| 25 | Retrieve REST Object Details | GET | `/api/json/ncmconfiglets/getMKeyObjectDetails` | [#retrieverestobjectdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#retrieverestobjectdetails) |
| 26 | Get Associated REST Configlets | GET | `/api/json/ncmconfiglets/getRESTListActions` | [#getassociatedrestconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getassociatedrestconfiglets) |
| 27 | Get REST Configlets History | GET | `/api/json/ncmconfiglets/getRESTConfigletHistory` | [#getrestconfigletshistory](https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestconfigletshistory) |

## Controllers

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Add Edit Controller | POST | `/api/json/ncmcontrollers/addEditController` | [#addeditcontroller](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#addeditcontroller) |
| 2 | Delete Controller | POST | `/api/json/ncmcontrollers/deleteController` | [#deletecontroller](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#deletecontroller) |
| 3 | Get Controller Details | GET | `/api/json/ncmcontrollers/getControllerDetails` | [#getcontrollerdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollerdetails) |
| 4 | Refresh Controller Inventory | POST | `/api/json/ncmcontrollers/refreshControllerInventory` | [#refreshcontrollerinventory](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#refreshcontrollerinventory) |
| 5 | Get Controller Templates | GET | `/api/json/ncmcontrollers/getControllerTemplates` | [#getcontrollertemplates](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollertemplates) |
| 6 | Get Controller Credential Fields | GET | `/api/json/ncmcontrollers/getControllerCredentialFields` | [#getcontrollercredentialfields](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollercredentialfields) |
| 7 | List Controllers | GET | `/api/json/ncmcontrollers/listControllers` | [#listcontrollers](https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#listcontrollers) |

## Dashboard

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get DashBoard Summary Mobile | GET | `/api/json/ncmdashboard/getDashboardSummaryMobile` | [#getdashboardsummarymobile](https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getdashboardsummarymobile) |
| 2 | Get Configuration Conflict Status | GET | `/api/json/ncmdashboard/getConfigConflictStatus` | [#getconfigurationconflictstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getconfigurationconflictstatus) |
| 3 | Get Compliance Status | GET | `/api/json/ncmdashboard/getComplianceStatus` | [#getcompliancestatus](https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getcompliancestatus) |

## Enterprise

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | OPManager List Probes | GET | `/api/json/admin/listProbes` | [#opmanagerlistprobes](https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#opmanagerlistprobes) |
| 2 | NCM List Probes | GET | `/api/json/enterprise/listProbes` | [#ncmlistprobes](https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#ncmlistprobes) |

## EOL

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Start EOL Data Sync Process | POST | `/api/json/ncmeol/startEolDataSyncProcess` | [#starteoldatasyncprocess](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#starteoldatasyncprocess) |
| 2 | Get EOL Last Updated Details | GET | `/api/json/ncmeol/getEolLastUpdatedDetails` | [#geteollastupdateddetails](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteollastupdateddetails) |
| 3 | Set EOL Periodic Update Time | POST | `/api/json/ncmeol/setEolPeriodicUpdateTime` | [#seteolperiodicupdatetime](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#seteolperiodicupdatetime) |
| 4 | Get EOL Filter Details | GET | `/api/json/ncmeol/getEolFilterDetails` | [#geteolfilterdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolfilterdetails) |
| 5 | Get EOL Details | GET | `/api/json/ncmeol/getEolDetails` | [#geteoldetails](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteoldetails) |
| 6 | Get EOL Dashboard Status | GET | `/api/json/ncmeol/getEolDashboardStats` | [#geteoldashboardstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteoldashboardstatus) |
| 7 | Get EOL Summary | GET | `/api/json/ncmeol/getEolSummary` | [#geteolsummary](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolsummary) |
| 8 | Get Upcoming EOL Devices | GET | `/api/json/ncmeol/getUpcomingEolDevices` | [#getupcomingeoldevices](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getupcomingeoldevices) |
| 9 | Get Recently Expired EOL Devices | GET | `/api/json/ncmeol/getRecentlyExpiredEolDevices` | [#getrecentlyexpiredeoldevices](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getrecentlyexpiredeoldevices) |
| 10 | Get Replacement Available EOL devices | GET | `/api/json/ncmeol/getReplacementAvailableEolDevices` | [#getreplacementavailableeoldevices](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getreplacementavailableeoldevices) |
| 11 | Get EOL UnVerified Models | GET | `/api/json/ncmeol/getEolUnVerifiedModels` | [#geteolunverifiedmodels](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolunverifiedmodels) |
| 12 | Get Vendor Based EOL Supported Vendors | GET | `/api/json/ncmeol/getVendorBasedEolSupportedVendors` | [#getvendorbasedeolsupportedvendors](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolsupportedvendors) |
| 13 | Get Vendor Based EOL Grid Data | GET | `/api/json/ncmeol/getVendorBasedEolGridData` | [#getvendorbasedeolgriddata](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolgriddata) |
| 14 | Get Vendor Based EOL Col Data | GET | `/api/json/ncmeol/getVendorBasedEolColData` | [#getvendorbasedeolcoldata](https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolcoldata) |

## PAM

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Configure Password Manager | POST | `/api/json/pam/configure` | [#configurepasswordmanager](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#configurepasswordmanager) |
| 2 | Generate Application Token | POST | `/api/json/pam/generateAppToken` | [#generateapplicationtoken](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#generateapplicationtoken) |
| 3 | Get Password Manager Settings | GET | `/api/json/pam/getSettings` | [#getpasswordmanagersettings](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpasswordmanagersettings) |
| 4 | Sync Device Passwords from PAM | POST | `/api/json/pam/sync` | [#syncdevicepasswordsfrompam](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#syncdevicepasswordsfrompam) |
| 5 | Delete PAM Integration | POST | `/api/json/pam/delete` | [#deletepamintegration](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#deletepamintegration) |
| 6 | Test PAM Connectivity | POST | `/api/json/pam/test` | [#testpamconnectivity](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#testpamconnectivity) |
| 7 | Update PAM Integration Status | POST | `/api/json/pam/updatePAMStatus` | [#updatepamintegrationstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#updatepamintegrationstatus) |
| 8 | Retrieve PAM Users | GET | `/api/json/pam/getUsers` | [#retrievepamusers](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievepamusers) |
| 9 | Schedule PAM Tasks | POST | `/api/json/pam/schedule` | [#schedulepamtasks](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#schedulepamtasks) |
| 10 | Get PAM Task Details | GET | `/api/json/pam/getSchedule` | [#getpamtaskdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpamtaskdetails) |
| 11 | PAM Configuration Status | GET | `/api/json/pam/isPAMConfigured` | [#pamconfigurationstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#pamconfigurationstatus) |
| 12 | Retrieve Sync Operations | GET | `/api/json/pam/getSyncTasks` | [#retrievesyncoperations](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncoperations) |
| 13 | Retrieve Sync Operation Accounts | GET | `/api/json/pam/getSyncAccounts` | [#retrievesyncoperationaccounts](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncoperationaccounts) |
| 14 | Retrieve Synced Resources | GET | `/api/json/pam/getSharedResources` | [#retrievesyncedresources](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesyncedresources) |
| 15 | Retrieve Shared Accounts for Resource | GET | `/api/json/pam/getSharedAccounts` | [#retrievesharedaccountsforresource](https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievesharedaccountsforresource) |

## Reports

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Request To Update EOL Data | POST | `/api/json/ncmreports/requestToUpdateEOLEOSData` | [#requesttoupdateeoldata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#requesttoupdateeoldata) |
| 2 | Firmware Vulnerabilities CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitiescsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescsvxlsxreport) |
| 3 | Firmware Vulnerabilities Exposed Devices CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitiesexposeddevicescsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesexposeddevicescsvxlsxreport) |
| 4 | Firmware Vulnerabilities CVE CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitiescvecsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescvecsvxlsxreport) |
| 5 | Firmware Vulnerabilities History CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitieshistorycsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitieshistorycsvxlsxreport) |
| 6 | Firmware Vulnerabilities Patches CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitiespatchescsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiespatchescsvxlsxreport) |
| 7 | Firmware Vulnerabilities Fix Trend CSV XLSX Report | GET | `/client/api/json/ncmreports/exportFVReport` | [#firmwarevulnerabilitiesfixtrendcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesfixtrendcsvxlsxreport) |
| 8 | Hardware Inventory PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#hardwareinventorypdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventorypdfreport) |
| 9 | OS Version PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#osversionpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionpdfreport) |
| 10 | Device Model PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicemodelpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelpdfreport) |
| 11 | Device Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicestatuspdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatuspdfreport) |
| 12 | Device Management Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicemanagementstatuspdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemanagementstatuspdfreport) |
| 13 | Conflict PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#conflictpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#conflictpdfreport) |
| 14 | Device EOL PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#deviceeolpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceeolpdfreport) |
| 15 | Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#compliancepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancepdfreport) |
| 16 | Firmware Vulnerabilities Device PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilitiesdevicepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesdevicepdfreport) |
| 17 | Firmware Vulnerabilities CVE PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilitiescvepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescvepdfreport) |
| 18 | Firmware Vulnerabilities Version PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilitiesversionpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesversionpdfreport) |
| 19 | OS Version History PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#osversionhistorypdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorypdfreport) |
| 20 | Device Credential Profiles PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicecredentialprofilespdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilespdfreport) |
| 21 | Device Credentials PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicecredentialspdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialspdfreport) |
| 22 | User Access PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#useraccesspdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccesspdfreport) |
| 23 | Configuration Upload Request PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#configurationuploadrequestpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationuploadrequestpdfreport) |
| 24 | User Audit PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#userauditpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditpdfreport) |
| 25 | Configuration Review PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#configurationreviewpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreviewpdfreport) |
| 26 | BackUp Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#backupstatuspdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuspdfreport) |
| 27 | Config Changes PDF Reports | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#configchangespdfreports](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangespdfreports) |
| 28 | Config Changes Trend PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#configchangestrendpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangestrendpdfreport) |
| 29 | Custom PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#custompdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#custompdfreport) |
| 30 | Operation Audit PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#operationauditpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#operationauditpdfreport) |
| 31 | Device Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicecompliancepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecompliancepdfreport) |
| 32 | Policy Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#policycompliancepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#policycompliancepdfreport) |
| 33 | Config Diff PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#configdiffpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configdiffpdfreport) |
| 34 | Custom Template Result PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#customtemplateresultpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultpdfreport) |
| 35 | Firmware Vulnerability and Patch PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilityandpatchpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityandpatchpdfreport) |
| 36 | Firmware Vulnerability Fix Trend PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilityfixtrendpdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityfixtrendpdfreport) |
| 37 | Firmware Vulnerability Fix Trend CVE PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#firmwarevulnerabilityfixtrendcvepdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityfixtrendcvepdfreport) |
| 38 | Device Vulnerability History PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#devicevulnerabilityhistorypdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicevulnerabilityhistorypdfreport) |
| 39 | Discovery PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | [#discoverypdfreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#discoverypdfreport) |
| 40 | Hardware Inventory Report Data | GET | `/api/json/ncmreports/getNetworkInvReport` | [#hardwareinventoryreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventoryreportdata) |
| 41 | Firmware Inventory Pre Render | GET | `/api/json/ncmreports/getUserAccessReport` | [#firmwareinventoryprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryprerender) |
| 42 | Firmware Inventory Report Pre Render | GET | `/api/json/ncmreports/getFirmwareInvPrerender` | [#firmwareinventoryreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryreportprerender) |
| 43 | Configuration Report Pre Render | GET | `/api/json/ncmreports/getPCIReportPreRender` | [#configurationreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreportprerender) |
| 44 | Firmware Inventory Report Data | GET | `/api/json/ncmreports/getFirmwareInvReport` | [#firmwareinventoryreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryreportdata) |
| 45 | Device Model Inventory Report Pre Render | GET | `/api/json/ncmreports/getDeviceModelInvPrerender` | [#devicemodelinventoryreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelinventoryreportprerender) |
| 46 | Device Model Inventory Report Data | GET | `/api/json/ncmreports/getDeviceModelInvReport` | [#devicemodelinventoryreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelinventoryreportdata) |
| 47 | Config Changes Report Data | GET | `/api/json/ncmreports/getConfigChangesReport` | [#configchangesreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangesreportdata) |
| 48 | Config Changes Status Data | GET | `/api/json/ncmreports/getconfigChangesStatus` | [#configchangesstatusdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangesstatusdata) |
| 49 | Device Status Report Data | GET | `/api/json/ncmreports/getDeviceStatusReport` | [#devicestatusreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatusreportdata) |
| 50 | Device MGMT Status Report Data | GET | `/api/json/ncmreports/getDeviceMgmtStatusReport` | [#devicemgmtstatusreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemgmtstatusreportdata) |
| 51 | Device Audit Report Pre Render | GET | `/api/json/ncmreports/getDeviceAuditPrerender` | [#deviceauditreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceauditreportprerender) |
| 52 | Device Audit Report Data | GET | `/api/json/ncmreports/getDeviceAuditReport` | [#deviceauditreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceauditreportdata) |
| 53 | Device Status Report Pre Render | GET | `/api/json/ncmreports/getDevStatusPrerender` | [#devicestatusreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatusreportprerender) |
| 54 | Device MGMT Status Report Pre Render | GET | `/api/json/ncmreports/getDevMgmtStatusPrerender` | [#devicemgmtstatusreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemgmtstatusreportprerender) |
| 55 | Config Change Trend Report Data | GET | `/api/json/ncmreports/getConfigChangeTrendReport` | [#configchangetrendreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangetrendreportdata) |
| 56 | Change Trend Report Data | GET | `/api/json/ncmreports/getChangeTrendReport` | [#changetrendreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#changetrendreportdata) |
| 57 | Firmware Inventory Inner Data | GET | `/api/json/ncmreports/getFirmwareInvInnerData` | [#firmwareinventoryinnerdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwareinventoryinnerdata) |
| 58 | Device Inventory inner Data | GET | `/api/json/ncmreports/getDeviceInvInnerData` | [#deviceinventoryinnerdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceinventoryinnerdata) |
| 59 | Device Response | GET | `/api/json/ncmreports/getDevResponse` | [#deviceresponse](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceresponse) |
| 60 | User Audit Report Data | GET | `/api/json/ncmreports/getUserAuditReport` | [#userauditreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditreportdata) |
| 61 | StartUp Running Conflict Report Pre Render | GET | `/api/json/ncmreports/getStarupRunningConflictPreRender` | [#startuprunningconflictreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#startuprunningconflictreportprerender) |
| 62 | Config Change Report Pre Render | GET | `/api/json/ncmreports/getConfigChangeReportPreRender` | [#configchangereportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangereportprerender) |
| 63 | Config Change Trend Report Pre Render | GET | `/api/json/ncmreports/getConfigChangeTrendReportPreRender` | [#configchangetrendreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangetrendreportprerender) |
| 64 | EOL EOS Report Pre Render | GET | `/api/json/ncmreports/getEOLEOSReportPreRender` | [#eoleosreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#eoleosreportprerender) |
| 65 | Compliance Report Pre Render | GET | `/api/json/ncmreports/getComplianceReportPreRender` | [#compliancereportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancereportprerender) |
| 66 | User Access Report Pre Render | GET | `/api/json/ncmreports/getUserAccessReportPreRender` | [#useraccessreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccessreportprerender) |
| 67 | Config Upload Req Report Pre Render | GET | `/api/json/ncmreports/getConfigUploadReqReportPreRender` | [#configuploadreqreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configuploadreqreportprerender) |
| 68 | User Audit Report Pre Render | GET | `/api/json/ncmreports/getUserAuditReportPreRender` | [#userauditreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditreportprerender) |
| 69 | Send Report Mail | POST | `/api/json/ncmreports/sendReportMail` | [#sendreportmail](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#sendreportmail) |
| 70 | Update EOL | POST | `/api/json/ncmreports/updateEOL` | [#updateeol](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#updateeol) |
| 71 | Config Change Inner Data | GET | `/api/json/ncmreports/exeConfigChangeInnerData` | [#configchangeinnerdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangeinnerdata) |
| 72 | Firmware Vulnerability CVE Pre Render | GET | `/api/json/ncmreports/getFirmwareVulnerabilityCVERender` | [#firmwarevulnerabilitycveprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitycveprerender) |
| 73 | Firmware Vulnerability Device Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulDeviceReportRender` | [#firmwarevulnerabilitydevicereportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitydevicereportprerender) |
| 74 | Firmware Vulnerability CVE Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulCVEReportRender` | [#firmwarevulnerabilitycvereportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitycvereportprerender) |
| 75 | Firmware Vulnerability Version Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulVersionReportRender` | [#firmwarevulnerabilityversionreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilityversionreportprerender) |
| 76 | Firmware Vulnerability Patch Report Pre Render | GET | `/api/json/ncmreports/getFirmVulnPatchReportRender` | [#firmwarevulnerabilitypatchreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitypatchreportprerender) |
| 77 | BackUp Status Report Data | GET | `/api/json/ncmreports/getBackupStatusReport` | [#backupstatusreportdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusreportdata) |
| 78 | BackUp Status Report Pre Render | GET | `/api/json/ncmreports/getBackupStatusReportRenderer` | [#backupstatusreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusreportprerender) |
| 79 | FV Fix Trend Report Pre Render | GET | `/api/json/ncmreports/getFvFixTrendReportPreRender` | [#fvfixtrendreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvfixtrendreportprerender) |
| 80 | FV Fix Trend CVE Report Pre Render | GET | `/api/json/ncmreports/getFvFixTrendCveReportPreRender` | [#fvfixtrendcvereportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvfixtrendcvereportprerender) |
| 81 | FV Device Vuln History Report Pre Render | GET | `/api/json/ncmreports/getFvDeviceVulnHistoryReportPreRender` | [#fvdevicevulnhistoryreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdevicevulnhistoryreportprerender) |
| 82 | OS version History Report Pre Render | GET | `/api/json/ncmreports/getOsVersionHistoryReportPreRender` | [#osversionhistoryreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistoryreportprerender) |
| 83 | Device Credential Profiles Report Pre Render | GET | `/api/json/ncmreports/getDeviceCredentialProfilesReportPreRender` | [#devicecredentialprofilesreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesreportprerender) |
| 84 | Device Credentials Report Pre Render | GET | `/api/json/ncmreports/getDeviceCredentialsReportPreRender` | [#devicecredentialsreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsreportprerender) |
| 85 | FV Daily Trend Data | GET | `/api/json/ncmreports/getFVDailyTrendData` | [#fvdailytrenddata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrenddata) |
| 86 | FV Daily Trend CVE Data | GET | `/api/json/ncmreports/getFVDailyTrendDataSubGrid` | [#fvdailytrendcvedata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrendcvedata) |
| 87 | FV Daily Trend Graph Data | GET | `/api/json/ncmreports/getFVDailyTrendGraphData` | [#fvdailytrendgraphdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrendgraphdata) |
| 88 | Device Vuln History Data | GET | `/api/json/ncmreports/getDeviceVulnHistory` | [#devicevulnhistorydata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicevulnhistorydata) |
| 89 | Vuln Devices List Data | GET | `/api/json/ncmreports/getVulnDevicesList` | [#vulndeviceslistdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#vulndeviceslistdata) |
| 90 | OS version List Data | GET | `/api/json/ncmreports/getOsVersionsList` | [#osversionlistdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionlistdata) |
| 91 | OS Version History Data | GET | `/api/json/ncmreports/getOsVersionHistory` | [#osversionhistorydata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorydata) |
| 92 | Device Credential Profiles Data | GET | `/api/json/ncmreports/getDeviceCredentialProfiles` | [#devicecredentialprofilesdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesdata) |
| 93 | Device Credentials Data | GET | `/api/json/ncmreports/getDeviceCredentials` | [#devicecredentialsdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsdata) |
| 94 | Devices And Columns Of Device Type | GET | `/api/json/ncmreports/getDevicesAndColumnsOfDevType` | [#devicesandcolumnsofdevicetype](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicesandcolumnsofdevicetype) |
| 95 | Add Advance Report | POST | `/api/json/ncmreports/addAdvReport` | [#addadvancereport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#addadvancereport) |
| 96 | Edit Advance Report | POST | `/api/json/ncmreports/editAdvReport` | [#editadvancereport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editadvancereport) |
| 97 | Delete Advance Report | POST | `/api/json/ncmreports/deleteAdvReport` | [#deleteadvancereport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deleteadvancereport) |
| 98 | Get Advance Report Details | GET | `/api/json/ncmreports/getAdvReportDetails` | [#getadvancereportdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportdetails) |
| 99 | Get Advance Report List | GET | `/api/json/ncmreports/getAdvReportList` | [#getadvancereportlist](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportlist) |
| 100 | Export Advance Report | GET | `/api/json/ncmreports/exportAdvReport` | [#exportadvancereport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#exportadvancereport) |
| 101 | Get Advance Report Meta | GET | `/api/json/ncmreports/getAdvReportMeta` | [#getadvancereportmeta](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportmeta) |
| 102 | Load Advance Report | GET | `/api/json/ncmreports/loadAdvReport` | [#loadadvancereport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#loadadvancereport) |
| 103 | Add New Custom Report | POST | `/api/json/ncmreports/addNewCustomReport` | [#addnewcustomreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#addnewcustomreport) |
| 104 | Edit Custom Report | POST | `/api/json/ncmreports/editCustomReport` | [#editcustomreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editcustomreport) |
| 105 | Update Custom Report | POST | `/api/json/ncmreports/updateCustomReport` | [#updatecustomreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#updatecustomreport) |
| 106 | Show Custom Report Details | GET | `/api/json/ncmreports/showCustomReportDetails` | [#showcustomreportdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#showcustomreportdetails) |
| 107 | List Of Custom Report | GET | `/api/json/ncmreports/getListOfCustomReports` | [#listofcustomreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#listofcustomreport) |
| 108 | Custom Report Column Name and Model | GET | `/api/json/ncmreports/getCustomReportColNameandModels` | [#customreportcolumnnameandmodel](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customreportcolumnnameandmodel) |
| 109 | Hardware Inventory CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#hardwareinventorycsvreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventorycsvreport) |
| 110 | OS Version CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#osversioncsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversioncsvxlsxreport) |
| 111 | Device Model CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#devicemodelcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemodelcsvxlsxreport) |
| 112 | Device Management Status CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#devicemanagementstatuscsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemanagementstatuscsvxlsxreport) |
| 113 | Device Status CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#devicestatuscsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicestatuscsvxlsxreport) |
| 114 | Operation Audit CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#operationauditcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#operationauditcsvxlsxreport) |
| 115 | Conflict CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#conflictcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#conflictcsvxlsxreport) |
| 116 | Configuration Change Annotation CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#configurationchangeannotationcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationchangeannotationcsvxlsxreport) |
| 117 | Device EOL CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#deviceeolcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceeolcsvxlsxreport) |
| 118 | Compliance CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#compliancecsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#compliancecsvxlsxreport) |
| 119 | User Access CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#useraccesscsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccesscsvxlsxreport) |
| 120 | User Audit CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#userauditcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditcsvxlsxreport) |
| 121 | Configuration Review CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#configurationreviewcsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreviewcsvxlsxreport) |
| 122 | OS Version History CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#osversionhistorycsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorycsvxlsxreport) |
| 123 | Device Credential Profiles CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#devicecredentialprofilescsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilescsvxlsxreport) |
| 124 | Device Credentials CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#devicecredentialscsvxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialscsvxlsxreport) |
| 125 | BackUp Status CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#backupstatuscsvreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuscsvreport) |
| 126 | Custom CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#customcsvreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customcsvreport) |
| 127 | Custom Template Result CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#customtemplateresultcsvreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultcsvreport) |
| 128 | Discovery CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | [#discoverycsvreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#discoverycsvreport) |
| 129 | Show Compliance Custom Details | GET | `/api/json/ncmreports/showComplianceCustomReportsDetails` | [#showcompliancecustomdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#showcompliancecustomdetails) |
| 130 | Hardware Inventory XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#hardwareinventoryxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventoryxlsxreport) |
| 131 | OS Version XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#osversionxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionxlsxreport) |
| 132 | Device Credential Profiles XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#devicecredentialprofilesxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialprofilesxlsxreport) |
| 133 | Device Credentials XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#devicecredentialsxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicecredentialsxlsxreport) |
| 134 | Custom XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#customxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customxlsxreport) |
| 135 | BackUp Status XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#backupstatusxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusxlsxreport) |
| 136 | Custom Template Result XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | [#customtemplateresultxlsxreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultxlsxreport) |
| 137 | CustomTemplate Result Text Report | GET | `/api/json/ncmreports/NCMReportTextGenerator` | [#customtemplateresulttextreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresulttextreport) |
| 138 | Annotation Report Pre Render | GET | `/api/json/ncmreports/getAnnotationReportPreRender` | [#annotationreportprerender](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#annotationreportprerender) |
| 139 | Delete Custom Report | POST | `/api/json/ncmreports/deleteCustomReport` | [#deletecustomreport](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deletecustomreport) |
| 140 | Get Device Audit Filter Details | GET | `/api/json/ncmreports/getDeviceAuditFilterDetails` | [#getdeviceauditfilterdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getdeviceauditfilterdetails) |
| 141 | Get Backup Health Data | GET | `/api/json/ncmreports/getBackupHealthData` | [#getbackuphealthdata](https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getbackuphealthdata) |

## Settings

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | List Block Exclude Criteria | GET | `/api/json/ncmsettings/listAllBlockExcludeCriteria` | [#listblockexcludecriteria](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listblockexcludecriteria) |
| 2 | Primary Mail Setup Status | GET | `/api/json/ncmsettings/hasPrimaryMailSettings` | [#primarymailsetupstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#primarymailsetupstatus) |
| 3 | Execute Schedule | POST | `/api/json/ncmsettings/runSchedule` | [#executeschedule](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeschedule) |
| 4 | Get Syslog Blocked Ips | GET | `/api/json/ncmsettings/getSysLogBlockedHosts` | [#getsyslogblockedips](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsyslogblockedips) |
| 5 | Unblock Syslog Blocked Ips | POST | `/api/json/ncmsettings/removeSysLogBlocedHosts` | [#unblocksyslogblockedips](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#unblocksyslogblockedips) |
| 6 | List Configlets | GET | `/api/json/ncmsettings/listAllConfiglets` | [#listconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listconfiglets) |
| 7 | Add Flow Configlet | POST | `/api/json/ncmsettings/addFlowConfiglets` | [#addflowconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addflowconfiglet) |
| 8 | Get List of Flow Configlets | GET | `/api/json/ncmsettings/addFlowConfigletsPreRender` | [#getlistofflowconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getlistofflowconfiglets) |
| 9 | Get Flow Configlet Details | GET | `"http://localhost:8060/api/json/ncmsettings/getExportConfiglet` | [#getflowconfigletdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getflowconfigletdetails) |
| 10 | Get Configlet Execution History | GET | `/api/json/ncmsettings/listExecutionHistory` | [#getconfigletexecutionhistory](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletexecutionhistory) |
| 11 | List All Schedules | GET | `/api/json/ncmsettings/allSchedules` | [#listallschedules](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallschedules) |
| 12 | List All Show Commands | GET | `/api/json/ncmsettings/allshowCommands` | [#listallshowcommands](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallshowcommands) |
| 13 | List Export Configuration Execution History | GET | `/api/json/ncmsettings/exportConfigs` | [#listexportconfigurationexecutionhistory](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listexportconfigurationexecutionhistory) |
| 14 | List All Pending Requests | GET | `/api/json/ncmsettings/pendingRequests` | [#listallpendingrequests](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallpendingrequests) |
| 15 | List All Approved Requests | GET | `/api/json/ncmsettings/approvedRequests` | [#listallapprovedrequests](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallapprovedrequests) |
| 16 | List All Rejected Requests | GET | `/api/json/ncmsettings/rejectedRequests` | [#listallrejectedrequests](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallrejectedrequests) |
| 17 | List Executable Approved Requests | GET | `/api/json/ncmsettings/getApprovedList` | [#listexecutableapprovedrequests](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listexecutableapprovedrequests) |
| 18 | List Label | GET | `/api/json/ncmsettings/labelList` | [#listlabel](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listlabel) |
| 19 | Get Schedule Execution History | GET | `/api/json/ncmsettings/getscheduleAudit` | [#getscheduleexecutionhistory](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getscheduleexecutionhistory) |
| 20 | List All Credential Profiles | GET | `/api/json/ncmsettings/credProfList` | [#listallcredentialprofiles](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallcredentialprofiles) |
| 21 | Device CLI Configlet Result | GET | `/api/json/ncmsettings/detailedResult` | [#devicecliconfigletresult](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicecliconfigletresult) |
| 22 | Device REST Configlet Result | GET | `/api/json/ncmsettings/NCMPopulateRestConfigletExecDetails` | [#devicerestconfigletresult](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicerestconfigletresult) |
| 23 | List All SSH Key Profiles | GET | `/api/json/ncmsettings/listNCMSSHKeys` | [#listallsshkeyprofiles](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallsshkeyprofiles) |
| 24 | Associate Credentials | POST | `/api/json/ncmsettings/assocCredential` | [#associatecredentials](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#associatecredentials) |
| 25 | Test Credentials | GET | `/api/json/ncmsettings/saveandTestResult` | [#testcredentials](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#testcredentials) |
| 26 | Edit Configlet | POST | `/api/json/ncmsettings/updateConfiglet` | [#editconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editconfiglet) |
| 27 | Add Configlet | POST | `/api/json/ncmsettings/updateConfiglet` | [#addconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addconfiglet) |
| 28 | Get SNMP Profile List | GET | `/api/json/ncmsettings/getSNMPProfiles` | [#getsnmpprofilelist](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmpprofilelist) |
| 29 | List Supported Vendors | GET | `/api/json/ncmsettings/vendorList` | [#listsupportedvendors](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listsupportedvendors) |
| 30 | Get Device Type for Vendor | GET | `/api/json/ncmsettings/deviceType` | [#getdevicetypeforvendor](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetypeforvendor) |
| 31 | Check DNS Resolution Status | POST | `/api/json/ncmsettings/checkDNSName` | [#checkdnsresolutionstatus](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#checkdnsresolutionstatus) |
| 32 | Ping Device | POST | `/api/json/ncmsettings/pingCheck` | [#pingdevice](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#pingdevice) |
| 33 | Get Associated Credential | POST | `/api/json/ncmsettings/getCredentials` | [#getassociatedcredential](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getassociatedcredential) |
| 34 | Add Credential Profile | POST | `/api/json/ncmsettings/addSharedProfile` | [#addcredentialprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addcredentialprofile) |
| 35 | Get Credetial Profile Info | GET | `/api/json/ncmsettings/credentialPreRenders` | [#getcredetialprofileinfo](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcredetialprofileinfo) |
| 36 | Edit Credential Profile | POST | `/api/json/ncmsettings/updateSharedProfile` | [#editcredentialprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editcredentialprofile) |
| 37 | Get Configlet Pre Execution Details | GET | `/api/json/ncmsettings/exeTemplatePreRenders` | [#getconfigletpreexecutiondetails](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletpreexecutiondetails) |
| 38 | Get Configlet Details | GET | `/api/json/ncmsettings/configletPreRenders` | [#getconfigletdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletdetails) |
| 39 | Delete Schedule Audit | POST | `/api/json/ncmsettings/deleteScheduleAudit` | [#deletescheduleaudit](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletescheduleaudit) |
| 40 | Delete Credential Profile | POST | `/api/json/ncmsettings/deleteCredentials` | [#deletecredentialprofile](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletecredentialprofile) |
| 41 | Add Label | POST | `/api/json/ncmsettings/addLabel` | [#addlabel](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addlabel) |
| 42 | Get Command Details | GET | `/api/json/ncmsettings/commandPreRender` | [#getcommanddetails](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcommanddetails) |
| 43 | List All Sysoids | GET | `/api/json/ncmsettings/allSysOID` | [#listallsysoids](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallsysoids) |
| 44 | Execute Configlet | POST | `/api/json/ncmsettings/execConfiglet` | [#executeconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeconfiglet) |
| 45 | Execute Flow Configlet | POST | `/api/json/ncmsettings/exportFlowConfig` | [#executeflowconfiglet](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeflowconfiglet) |
| 46 | CLI Configlet Execution Summary | GET | `/api/json/ncmsettings/detailedExecResult` | [#cliconfigletexecutionsummary](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#cliconfigletexecutionsummary) |
| 47 | Get Server Settings | GET | `/api/json/ncmsettings/serverSettings` | [#getserversettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getserversettings) |
| 48 | Edit Server Settings | POST | `/api/json/ncmsettings/updateServerSettings` | [#editserversettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editserversettings) |
| 49 | List Line Exclude Criteria | GET | `/api/json/ncmsettings/excludeCriteria` | [#listlineexcludecriteria](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listlineexcludecriteria) |
| 50 | Get Device Template Details | GET | `/api/json/ncmsettings/getDeviceTemplateDetails` | [#getdevicetemplatedetails](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatedetails) |
| 51 | Get SNMP Trap Settings | GET | `/api/json/ncmsettings/snmpTrapSettingsPreRender` | [#getsnmptrapsettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmptrapsettings) |
| 52 | Get Custom Column | GET | `/api/json/ncmsettings/getCustColumns` | [#getcustomcolumn](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcustomcolumn) |
| 53 | Get NCM Diff Limit | GET | `/api/json/ncmsettings/getNCMDiffLimit` | [#getncmdifflimit](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getncmdifflimit) |
| 54 | Delete Device Template | POST | `/api/json/ncmsettings/deleteDeviceTemplate` | [#deletedevicetemplate](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletedevicetemplate) |
| 55 | Get SSH Settings | GET | `/api/json/ncmsettings/getSSHSettings` | [#getsshsettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsshsettings) |
| 56 | Get SCP Server Settings | GET | `/api/json/ncmsettings/getSCPDetails` | [#getscpserversettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getscpserversettings) |
| 57 | Edit SCP Server Settings | POST | `/api/json/ncmsettings/updateSCPDetails` | [#editscpserversettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editscpserversettings) |
| 58 | Edit SSH Settings | POST | `/api/json/ncmsettings/updateSSHSettings` | [#editsshsettings](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editsshsettings) |
| 59 | Get Nipper Execution Result | GET | `/api/json/ncmsettings/getNipperDetailedExecResult` | [#getnipperexecutionresult](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getnipperexecutionresult) |
| 60 | Add Discovered Devices | POST | `/api/json/ncmsettings/addDiscoveredResources` | [#adddiscovereddevices](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddiscovereddevices) |
| 61 | Get Discovery Status | GET | `/api/json/ncmsettings/getDiscoveryStatus` | [#getdiscoverystatus](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverystatus) |
| 62 | Get Discovery Detailed Report | GET | `/api/json/ncmsettings/getDiscoveryDetails` | [#getdiscoverydetailedreport](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverydetailedreport) |
| 63 | Get ResourceIds for IPAddresses | GET | `/api/json/ncmsettings/getResourceIdsForIps` | [#getresourceidsforipaddresses](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getresourceidsforipaddresses) |
| 64 | Get Discovery Summary | GET | `/api/json/ncmsettings/getDiscoverySummary` | [#getdiscoverysummary](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverysummary) |
| 65 | Get Non Inventoried Devices | GET | `/api/json/ncmsettings/getNCMNonInventoriedDevices` | [#getnoninventorieddevices](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getnoninventorieddevices) |
| 66 | Get Probe Status | GET | `/api/json/ncmsettings/ncmeeGetProbeStatus` | [#getprobestatus](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobestatus) |
| 67 | List All Probes | GET | `/api/json/ncmsettings/ncmeeListProbes` | [#listallprobes](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallprobes) |
| 68 | Get ProbeId For Device | GET | `/api/json/ncmsettings/ncmeeGetProbeForDevice` | [#getprobeidfordevice](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobeidfordevice) |
| 69 | Get Probe Details for Device | GET | `/api/json/ncmsettings/ncmeeGetProbeDetailsForDevice` | [#getprobedetailsfordevice](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobedetailsfordevice) |
| 70 | Get Personality Vendor List | GET | `/api/json/ncmsettings/getNewDeviceTemplate` | [#getpersonalityvendorlist](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getpersonalityvendorlist) |
| 71 | Get Device Template Name | GET | `/api/json/ncmsettings/getDeviceTemplateName` | [#getdevicetemplatename](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatename) |
| 72 | Sync Service Now Devices | POST | `/api/json/ncmsettings/syncServiceNowDevicesWithNCM` | [#syncservicenowdevices](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#syncservicenowdevices) |
| 73 | List All Vendors | GET | `/api/json/ncmsettings/vendorMap` | [#listallvendors](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallvendors) |
| 74 | Vendorwise Configlets | GET | `/api/json/ncmsettings/getConfiglet` | [#vendorwiseconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwiseconfiglets) |
| 75 | Vendorwise Devices | GET | `/api/json/ncmsettings/getDevicesforVendor` | [#vendorwisedevices](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwisedevices) |
| 76 | Add Device | POST | `/api/json/ncmsettings/addDevice` | [#adddevice](https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddevice) |

## Tags

| # | API | Method | Endpoint | 文件連結 |
|---|---|---|---|---|
| 1 | Get All Credential Rules | GET | `/api/json/ncmtags/getAllCredentialRules` | [#getallcredentialrules](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#getallcredentialrules) |
| 2 | Render Credentials Rule | GET | `/api/json/ncmtags/renderCredentialsRule` | [#rendercredentialsrule](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#rendercredentialsrule) |
| 3 | Get Credential Rule Audit | GET | `/api/json/ncmtags/getCrRuleAudit` | [#getcredentialruleaudit](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#getcredentialruleaudit) |
| 4 | Delete Credential Rule Audit | POST | `/api/json/ncmtags/deleteCrRuleAudit` | [#deletecredentialruleaudit](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#deletecredentialruleaudit) |
| 5 | Get Tag Details | GET | `/api/json/ncmtags/tagPreRenders` | [#gettagdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagdetails) |
| 6 | Retrieve Tags Details | GET | `/api/json/ncmtags/tagsList` | [#retrievetagsdetails](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagsdetails) |
| 7 | List All Tags | GET | `/api/json/ncmtags/listAllTags` | [#listalltags](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listalltags) |
| 8 | Update Tag Custom Columns | POST | `/api/json/ncmtags/updateTagCustomColumnDetails` | [#updatetagcustomcolumns](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#updatetagcustomcolumns) |
| 9 | List Tag Devices | GET | `/api/json/ncmtags/listTagDevices` | [#listtagdevices](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagdevices) |
| 10 | List Tag Configlets | GET | `/api/json/ncmtags/listTagConfiglets` | [#listtagconfiglets](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagconfiglets) |
| 11 | List Tag Schedules | GET | `/api/json/ncmtags/listTagSchedules` | [#listtagschedules](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagschedules) |
| 12 | List Tag Policies | GET | `/api/json/ncmtags/listTagPolicies` | [#listtagpolicies](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagpolicies) |
| 13 | List Tag Device Groups | GET | `/api/json/ncmtags/listTagDGs` | [#listtagdevicegroups](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagdevicegroups) |
| 14 | List Tag Notifications | GET | `/api/json/ncmtags/listTagNotifications` | [#listtagnotifications](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagnotifications) |
| 15 | List Tag Credentials | GET | `/api/json/ncmtags/listTagCredentials` | [#listtagcredentials](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagcredentials) |
| 16 | List Tag SSH Keys | GET | `/api/json/ncmtags/listTagSSHKeys` | [#listtagsshkeys](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagsshkeys) |
| 17 | List Tag Users | GET | `/api/json/ncmtags/listTagUsers` | [#listtagusers](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#listtagusers) |
| 18 | Get Tag Custom Columns | GET | `/api/json/ncmtags/getTagCustomColumnDetails` | [#gettagcustomcolumns](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagcustomcolumns) |
| 19 | Associate Tag to Resource | POST | `/api/json/ncmtags/associateTagtoResource` | [#associatetagtoresource](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#associatetagtoresource) |
| 20 | Retrieve Tag Name | GET | `/api/json/ncmtags/getTagName` | [#retrievetagname](https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagname) |
