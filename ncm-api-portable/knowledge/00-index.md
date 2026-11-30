# NCM REST API 索引（全部 492 支）

每支 API 都有獨立文件：`<分類>__<anchor>.md`。CHANGES DATA = 會修改 NCM 資料，執行前必須取得使用者確認。

| 分類 | API | Method | Path | anchor | 會改資料 |
|---|---|---|---|---|---|
| Device | Get Unmanaged Devices | GET | `/api/json/v2/ncmdevice/getUnManagedDevices` | getunmanageddevices |  |
| Device | List All Devices | GET | `/api/json/ncmdevice/listAllDevices` | listalldevices |  |
| Device | List All Devices V2 | GET | `/api/json/v2/ncmdevice/listAllDevices` | listalldevicesv2 |  |
| Device | Device Summary | GET | `/api/json/ncmdevice/devSummary` | devicesummary |  |
| Device | Get Device Summary For ResourceID | GET | `/api/json/ncmdevice/getDevSummaryforResId` | getdevicesummaryforresourceid |  |
| Device | Update Device System Information | POST | `/api/json/ncmdevice/updateDevSysInfo` | updatedevicesysteminformation | YES |
| Device | Get Device Configlets History | GET | `/api/json/ncmdevice/getDevConfiglets` | getdeviceconfigletshistory |  |
| Device | Get Device Security Report | POST | `/api/json/ncmdevice/getDevReport` | getdevicesecurityreport | YES |
| Device | Add Device Group | POST | `/api/json/ncmdevice/addDeviceGroup` | adddevicegroup | YES |
| Device | Update Device Group | POST | `/api/json/ncmdevice/addDeviceGroup` | updatedevicegroup | YES |
| Device | Get Device Group List | GET | `/api/json/ncmdevice/getDeviceGroupsList` | getdevicegrouplist |  |
| Device | List Device Group Details | GET | `/api/json/ncmdevice/listDeviceGroupDetails` | listdevicegroupdetails |  |
| Device | BackUp Status | GET | `/api/json/ncmdevice/backupStatus` | backupstatus |  |
| Device | Manage Device | POST | `/api/json/ncmdevice/manage` | managedevice | YES |
| Device | Unmanage Device | POST | `/api/json/ncmdevice/unmanage` | unmanagedevice | YES |
| Device | EOL Data Not Available | GET | `/api/json/ncmdevice/eolDataNotAvailable` | eoldatanotavailable |  |
| Device | EOL Devices | GET | `/api/json/ncmdevice/eolDevices` | eoldevices |  |
| Device | EOL Announced Devices | GET | `/api/json/ncmdevice/eolAnnouncedDevices` | eolannounceddevices |  |
| Device | Update DNS | POST | `/api/json/ncmdevice/updateDNS` | updatedns | YES |
| Device | Device Group Add Prerender | GET | `/api/json/ncmdevice/deviceGroupEditPreRender` | devicegroupaddprerender |  |
| Device | Device Group Edit Prerender | GET | `/api/json/ncmdevice/deviceGroupEditPreRender` | devicegroupeditprerender |  |
| Device | Is Private Device Group | GET | `/api/json/ncmdevice/isPrivateDeviceGroup` | isprivatedevicegroup |  |
| Device | Get Resources For Groups | GET | `/api/json/ncmdevice/getResourcesForGroups` | getresourcesforgroups |  |
| Device | Get Cisco Inventory | GET | `/api/json/ncmdevice/getCiscoInventory` | getciscoinventory |  |
| Device | Upload Configuration Devices Prerender | GET | `/api/json/ncmdevice/uploadConfigDevicesPrerender` | uploadconfigurationdevicesprerender |  |
| Device | Upload Configuration Devices | POST | `/api/json/ncmdevice/uploadConfigDevices` | uploadconfigurationdevices | YES |
| Device | Upload Configuration Prerender By DraftID | GET | `/api/json/ncmdevice/uploadConfigPreRenders` | uploadconfigurationprerenderbydraftid |  |
| Device | Upload Configuration Prerender By VersionID | GET | `/api/json/ncmdevice/uploadConfigPreRenders` | uploadconfigurationprerenderbyversionid |  |
| Device | Device Templates | GET | `/api/json/v2/ncmdevice/deviceTemplates` | devicetemplates |  |
| Device | Multi Configuration Templates | GET | `/api/json/v2/ncmdevice/multiConfigTemplates` | multiconfigurationtemplates |  |
| Device | Shared Device Templates | GET | `/api/json/ncmdevice/sharedDeviceTemplates` | shareddevicetemplates |  |
| Device | Is IPAddress Available | GET | `/api/json/ncmdevice/isIPAvailable` | isipaddressavailable |  |
| Device | Configuration Conflicts | GET | `/api/json/ncmdevice/configConflicts` | configurationconflicts |  |
| Device | Configuration No Conflicts | GET | `/api/json/ncmdevice/configNoConflicts` | configurationnoconflicts |  |
| Device | Configuration Not Backed Up | GET | `/api/json/ncmdevice/configNotBackedUp` | configurationnotbackedup |  |
| Device | Get Resources | GET | `/api/json/ncmdevice/getResources` | getresources |  |
| Device | Get Configuration Contents | GET | `/api/json/ncmdevice/getConfigContents` | getconfigurationcontents |  |
| Device | Get Configuration File Types | GET | `/api/json/ncmdevice/getConfigFileTypes` | getconfigurationfiletypes |  |
| Device | Get NCM Devices List | GET | `/api/json/ncmdevice/getNCMDevicesList` | getncmdeviceslist |  |
| Device | Baseline Running Conflict | GET | `/api/json/ncmdevice/baseRunningConflict` | baselinerunningconflict |  |
| Device | Baseline Running No Conflict | GET | `/api/json/ncmdevice/baseRunningNoConflict` | baselinerunningnoconflict |  |
| Device | Update Host Using SNMP | POST | `/api/json/ncmdevice/updateHostUsingSNMP` | updatehostusingsnmp | YES |
| Device | Sync Hostname From OPM | POST | `"http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM` | synchostnamefromopm | YES |
| Device | Update NCM Interface Details | POST | `/api/json/ncmdevice/updateNCMInterfaceDetails` | updatencminterfacedetails | YES |
| Device | Discover VLAN Details | POST | `/api/json/ncmdevice/discoverVlanDetails` | discovervlandetails | YES |
| Device | Get Device VLAN Details | GET | `/api/json/ncmdevice/getDevVlanDetails` | getdevicevlandetails |  |
| Device | Get Interface VLAN Last Change Details | GET | `/api/json/ncmdevice/getIntfVlanLastChangeDetails` | getinterfacevlanlastchangedetails |  |
| Device | Get Device Interfaces | GET | `/api/json/ncmdevice/getV2DevInterfaces` | getdeviceinterfaces |  |
| Device | Get NCM Non Inventory Devices From OPM | GET | `/api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm` | getncmnoninventorydevicesfromopm |  |
| Device | Handle RMM Shortfall | POST | `/api/json/ncmdevice/handleRMMShortfall` | handlermmshortfall | YES |
| Device | Get Device Count | GET | `/api/json/ncmdevice/getDeviceCount` | getdevicecount |  |
| Device | Delete Device | POST | `/api/json/ncmdevice/deleteDevice` | deletedevice | YES |
| Device | Get Aruba Power Supply Details | GET | `/api/json/ncmdevice/getArubaPowerSupplyDetails` | getarubapowersupplydetails |  |
| Device | Get Aruba Module Details | GET | `/api/json/ncmdevice/getArubaModuleDetails` | getarubamoduledetails |  |
| Device | Get Aruba Stack Info Details | GET | `/api/json/ncmdevice/getArubaCXStackInfo` | getarubastackinfodetails |  |
| Device | Get Aruba Stack Member Details | GET | `/api/json/ncmdevice/getArubaCXStackMemberDetails` | getarubastackmemberdetails |  |
| Device | Get Aruba Transceiver Details | GET | `/api/json/ncmdevice/getArubaTransceiverDetails` | getarubatransceiverdetails |  |
| Device | Get Aruba Inventory Details | GET | `/api/json/ncmdevice/getArubaInventoryDetails` | getarubainventorydetails |  |
| Backup | Get Backup Operation History | GET | `/api/json/ncmbackup/getBackupsList` | getbackupoperationhistory |  |
| Backup | Get Recent Backup Operation History | GET | `/api/json/ncmbackup/getLastBackupsList` | getrecentbackupoperationhistory |  |
| Backup | Execute Backup | POST | `/api/json/ncmbackup/exeBackup` | executebackup | YES |
| Change Management | Get Change Management Template Details | GET | `/api/json/ncmchange/getNotificationActionDetails` | getchangemanagementtemplatedetails |  |
| Change Management | List All Change Management Template | GET | `/api/json/ncmchange/getNotificationActionList` | listallchangemanagementtemplate |  |
| Change Management | Add BackUp Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addbackupchangemanagementprofile | YES |
| Change Management | Add Configlets Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addconfigletschangemanagementprofile | YES |
| Change Management | Add Compliance Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addcompliancechangemanagementprofile | YES |
| Change Management | Add FirmwareVulnerability Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addfirmwarevulnerabilitychangemanagementprofile | YES |
| Change Management | Add ConfigChange Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addconfigchangechangemanagementprofile | YES |
| Change Management | Add Startup Conflict Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addstartupconflictchangemanagementprofile | YES |
| Change Management | Add BaseLine Conflict Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addbaselineconflictchangemanagementprofile | YES |
| Change Management | Add Approval Request Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addapprovalrequestchangemanagementprofile | YES |
| Change Management | Add EOL EOS Change Management Profile | POST | `/api/json/ncmchange/addNotificationRule` | addeoleoschangemanagementprofile | YES |
| Change Management | Delete Change Management Profile | POST | `/api/json/ncmchange/deleteNotificationRule` | deletechangemanagementprofile | YES |
| Change Management | Get Change management Profile Details | GET | `/api/json/ncmchange/getNotificationRuleDetails` | getchangemanagementprofiledetails |  |
| Change Management | Get Change Management Profile List | GET | `/api/json/ncmchange/getNotificationRuleList` | getchangemanagementprofilelist |  |
| Change Management | Toggle Change Management Profile | POST | `/api/json/ncmchange/toggleNotificationRuleStatus` | togglechangemanagementprofile | YES |
| Change Management | Delete Change Management Template | POST | `/api/json/ncmchange/deleteNotificationAction` | deletechangemanagementtemplate | YES |
| Change Management | Get Change Management Audit Report | GET | `/api/json/ncmchange/getNotificationRuleAudit` | getchangemanagementauditreport |  |
| Client | Get Api Client Grid | GET | `/api/json/ncmclient/getApiClientGrid` | getapiclientgrid |  |
| Compliance | Run Compliance Check | POST | `/api/json/v2/ncmcompliance/exeComplianceCheck` | runcompliancecheck | YES |
| Compliance | Get List of Compliance Rules | GET | `/api/json/ncmcompliance/getCmpRules` | getlistofcompliancerules |  |
| Compliance | Get All Compliance Rules V2 | GET | `/api/json/v2/ncmcompliance/getCmpRules` | getallcompliancerulesv2 |  |
| Compliance | Get All of Compliance Rule Groups | GET | `/api/json/ncmcompliance/getComplianceGroups` | getallofcompliancerulegroups |  |
| Compliance | Get All Compliance Rule Groups V2 | GET | `/api/json/v2/ncmcompliance/getComplianceGroups` | getallcompliancerulegroupsv2 |  |
| Compliance | Get Compliance Tree JSON Data | GET | `/api/json/ncmcompliance/getCompTreeData` | getcompliancetreejsondata |  |
| Compliance | Get Policy Group Metadata | GET | `/api/json/ncmcompliance/getPolicyGroupMetaData` | getpolicygroupmetadata |  |
| Compliance | Get Policy Metadata | GET | `/api/json/ncmcompliance/getPolicyMetaData` | getpolicymetadata |  |
| Compliance | Get Rule Group Metadata | GET | `/api/json/ncmcompliance/getRuleGroupMetaData` | getrulegroupmetadata |  |
| Compliance | Get Rule Metadata | GET | `/api/json/ncmcompliance/getRuleMetaData` | getrulemetadata |  |
| Compliance | Get All Command Template Names | GET | `/api/json/ncmcompliance/getCommandTemplates` | getallcommandtemplatenames |  |
| Compliance | Get All Global Variables | GET | `/api/json/ncmcompliance/getGlobalVariables` | getallglobalvariables |  |
| Compliance | Get Adhoc Result For Rules | GET | `/api/json/ncmcompliance/getAdhocRulesList` | getadhocresultforrules |  |
| Compliance | Get All Compliance Policy Names | GET | `/api/json/ncmcompliance/getAllPolicyNames` | getallcompliancepolicynames |  |
| Compliance | Get Complete Rule Result Details | GET | `/api/json/ncmcompliance/getRuleResult` | getcompleteruleresultdetails |  |
| Compliance | Get Command Execution Output | GET | `/api/json/ncmcompliance/getRuleCommandOutputResult` | getcommandexecutionoutput |  |
| Compliance | Get Command Template Details | GET | `/api/json/ncmcompliance/getCommandTemplateDetails` | getcommandtemplatedetails |  |
| Compliance | Get Compliance Details | GET | `/api/json/ncmcompliance/getComplianceDetails` | getcompliancedetails |  |
| Compliance | Get Policy Compliance Metadata V2 | GET | `/api/json/v2/ncmcompliance/getComplianceDetails` | getpolicycompliancemetadatav2 |  |
| Compliance | Get Policies of a Policy Standard | GET | `/api/json/ncmcompliance/getCompliancePoliciesList` | getpoliciesofapolicystandard |  |
| Compliance | Get Policy Column Model | GET | `/api/json/ncmcompliance/getColModelForPolicy` | getpolicycolumnmodel |  |
| Compliance | Get Policy Result Data | GET | `/api/json/ncmcompliance/getCompliancePolicyResult` | getpolicyresultdata |  |
| Compliance | Get Rule Group Column Model | GET | `/api/json/ncmcompliance/getColModelForRuleGroup` | getrulegroupcolumnmodel |  |
| Compliance | Get Rule Group Result Data | GET | `/api/json/ncmcompliance/getComplianceRuleGroupResult` | getrulegroupresultdata |  |
| Compliance | Get Compliance Rule Result | GET | `/api/json/ncmcompliance/getComplianceRuleResult` | getcomplianceruleresult |  |
| Compliance | Mark or Unmark a Policy as Favourite | POST | `/api/json/ncmcompliance/addRemovePolicyAsFavourite` | markorunmarkapolicyasfavourite | YES |
| Compliance | Get Rule Compliance Details | GET | `/api/json/ncmcompliance/getRuleCompliances` | getrulecompliancedetails |  |
| Compliance | Get Rule Compliance Details V2 | GET | `/api/json/v2/ncmcompliance/getRuleCompliances` | getrulecompliancedetailsv2 |  |
| Compliance | Export a Policy as XML | POST | `/api/json/ncmcompliance/exportPolicy` | exportapolicyasxml | YES |
| Compliance | Export Rule Groups as XML | POST | `/api/json/ncmcompliance/exportRuleGroup` | exportrulegroupsasxml | YES |
| Compliance | Export Rules as XML | POST | `/api/json/ncmcompliance/exportRule` | exportrulesasxml | YES |
| Compliance | Update Rule Compliance Status | POST | `/api/json/ncmcompliance/updateRuleComplianceStatus` | updaterulecompliancestatus | YES |
| Compliance | Enable a Policy or Rule Group or Rule | POST | `/api/json/ncmcompliance/enableDisableComplianceEntity` | enableapolicyorrulegrouporrule | YES |
| Compliance | Disable a Policy or Rule Group or Rule | POST | `/api/json/ncmcompliance/enableDisableComplianceEntity` | disableapolicyorrulegrouporrule | YES |
| Compliance | Get Compliance Popup Table | GET | `/api/json/v2/ncmcompliance/getCompliancePopupTable` | getcompliancepopuptable |  |
| Compliance | Get Rule Prerender Data | GET | `/api/json/v2/ncmcompliance/getRulePreRenders` | getruleprerenderdata |  |
| Compliance | Get Rule Group Associations | GET | `/api/json/ncmcompliance/getRuleGroupAssociation` | getrulegroupassociations |  |
| Compliance | Get Rule Associations | GET | `/api/json/ncmcompliance/getRuleAssociation` | getruleassociations |  |
| Compliance | Update Rule Group Associations | POST | `/api/json/ncmcompliance/ruleGroupAssociation` | updaterulegroupassociations | YES |
| Compliance | Update Rule Associations | POST | `/api/json/ncmcompliance/ruleAssociation` | updateruleassociations | YES |
| Compliance | Get Unassociated Policies List | GET | `/api/json/v2/ncmcompliance/getComplianceList` | getunassociatedpolicieslist |  |
| Compliance | Get List of Compliance Rule Groups v1 | GET | `/api/json/ncmcompliance/getComplianceGroups` | getlistofcompliancerulegroupsv1 |  |
| Compliance | Get Compliance Details v1 | GET | `/api/json/ncmcompliance/getComplianceDetails` | getcompliancedetailsv1 |  |
| Compliance | Get Rule Compliance Details v1 | GET | `/api/json/ncmcompliance/getRuleCompliances` | getrulecompliancedetailsv1 |  |
| Compliance | Associate Policies | POST | `/api/json/v2/ncmcompliance/exeAssociatePolicies` | associatepolicies | YES |
| Compliance | Associate Policies and Run Compliance Check | POST | `/api/json/v2/ncmcompliance/exeAssociatePolicies` | associatepoliciesandruncompliancecheck | YES |
| Compliance | Add Rule Group Prerender Data | GET | `/api/json/v2/ncmcompliance/getRuleGroupPreRenders` | addrulegroupprerenderdata |  |
| Compliance | Edit Rule Group Prerender Data | GET | `/api/json/v2/ncmcompliance/getRuleGroupPreRenders` | editrulegroupprerenderdata |  |
| Compliance | Edit Policy Prerender Data | GET | `/api/json/v2/ncmcompliance/getPolicyPreRenders` | editpolicyprerenderdata |  |
| Compliance | Add Policy Prerender Details | GET | `/api/json/v2/ncmcompliance/getPolicyPreRenders` | addpolicyprerenderdetails |  |
| Compliance | Get Resource Policy Information | GET | `/api/json/ncmcompliance/getResPolicyInfo` | getresourcepolicyinformation |  |
| Compliance | Get Central Policies List | GET | `/api/json/ncmcompliance/getCentralComplianceList` | getcentralpolicieslist |  |
| Compliance | Get Compliance Policy Violations | GET | `/api/json/ncmcompliance/getCompliancePolicyViolations` | getcompliancepolicyviolations |  |
| Compliance | Get FV Grid Severity Count | GET | `/api/json/ncmcompliance/getFirmwareVulnerabilityGridSeverityCount` | getfvgridseveritycount |  |
| Compliance | Get FV Details | GET | `/api/json/ncmcompliance/getFirmVulnDetails` | getfvdetails |  |
| Compliance | Get NCM FV List All Sub Grid | GET | `/api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid` | getncmfvlistallsubgrid |  |
| Compliance | Get FV Last Update Details | GET | `/api/json/ncmcompliance/getFVLastUpdatedDetails` | getfvlastupdatedetails |  |
| Compliance | Save FV Cve State Values | POST | `/api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues` | savefvcvestatevalues | YES |
| Compliance | Get Cve Details For FV Cve Search Tool | GET | `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool` | getcvedetailsforfvcvesearchtool |  |
| Compliance | Stop Cve Search Tool | GET | `/api/json/ncmcompliance/stopCveSearchTool` | stopcvesearchtool | YES |
| Compliance | Get Cve Grid Details For Search | GET | `/api/json/ncmcompliance/getCveGridDetailsForSearchTool` | getcvegriddetailsforsearch |  |
| Compliance | Get FV Dashboard Table | GET | `/api/json/ncmcompliance/getFirmwareVulnerabilityDashBoardTable` | getfvdashboardtable |  |
| Compliance | Get FV Grid | GET | `/api/json/ncmcompliance/getFirmVulnGrid` | getfvgrid |  |
| Compliance | Get Snap Shot FV Details | GET | `/api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails` | getsnapshotfvdetails |  |
| Compliance | Get Cve Details For FV | GET | `/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability` | getcvedetailsforfv |  |
| Compliance | Get Cve Affected Device Details | GET | `/api/json/ncmcompliance/getCveAffectedDeviceDetails` | getcveaffecteddevicedetails |  |
| Compliance | Start FV Sync Process | POST | `/api/json/ncmcompliance/startFirmwareVulDataSyncProcess` | startfvsyncprocess | YES |
| Compliance | Set FV Periodic Update Time | POST | `/api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime` | setfvperiodicupdatetime | YES |
| Compliance | Save Comment Val Cve Details | POST | `/api/json/ncmcompliance/saveCommentValCveDetails` | savecommentvalcvedetails | YES |
| Compliance | Get FV Device Report Table | GET | `/api/json/ncmcompliance/getFirmVulDeviceReportTable` | getfvdevicereporttable |  |
| Compliance | Get FV Version Dash Table | GET | `/api/json/ncmcompliance/getFirmVulVersionDashTable` | getfvversiondashtable |  |
| Compliance | Get FV Cve Severity Status | GET | `/api/json/ncmcompliance/getFirmVulCveSeverityStatus` | getfvcveseveritystatus |  |
| Compliance | Get FV Device Severity Status | GET | `/api/json/ncmcompliance/getFirmVulDeviceSeverityStatus` | getfvdeviceseveritystatus |  |
| Compliance | Get FV Version Severity Status | GET | `/api/json/ncmcompliance/getFirmVulVersionSeverityStatus` | getfvversionseveritystatus |  |
| Compliance | Get FV Dash Data Count | GET | `/api/json/ncmcompliance/getFirmVulDashDataCount` | getfvdashdatacount |  |
| Compliance | Get FV HV Device Dash Table | GET | `/api/json/ncmcompliance/getFirmVulHighVulDeviceDashTable` | getfvhvdevicedashtable |  |
| Compliance | Get FV Discover Dash Wid Get Count | GET | `/api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount` | getfvdiscoverdashwidgetcount |  |
| Compliance | Request FV Data Update | POST | `/api/json/ncmcompliance/requestFirmVulDataUpdate` | requestfvdataupdate | YES |
| Compliance | Get FV Exposed Devices List | GET | `/api/json/ncmcompliance/getFirmVulnExposedDevicesList` | getfvexposeddeviceslist |  |
| Compliance | Get FV Exposed Device Vul | GET | `/api/json/ncmcompliance/getFirmVulExposedDeviceVul` | getfvexposeddevicevul |  |
| Compliance | Get FV Version Sub Table | GET | `/api/json/ncmcompliance/getFirmVulVersionSubTable` | getfvversionsubtable |  |
| Compliance | Get FV Exposed Device Dash Count | GET | `/api/json/ncmcompliance/getFirmVulnExposedDeviceDashCount` | getfvexposeddevicedashcount |  |
| Compliance | Get FV Version Dist Dash Count | GET | `/api/json/ncmcompliance/getFirmVulnVersionDistDashCount` | getfvversiondistdashcount |  |
| Compliance | Get FV Device With Patches Count | GET | `/api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount` | getfvdevicewithpatchescount |  |
| Compliance | Get FV Patches List | GET | `/api/json/ncmcompliance/getFirmVulnPatchesList` | getfvpatcheslist |  |
| Compliance | Get FV Device Patches | GET | `/api/json/ncmcompliance/getFirmVulnDevicePatches` | getfvdevicepatches |  |
| Compliance | Get Patch Tree Details | GET | `/api/json/ncmcompliance/getPatchTreeDetails` | getpatchtreedetails |  |
| Compliance | Get FV Latest Patch Details | GET | `/api/json/ncmcompliance/getVulnLatestPatchDetails` | getfvlatestpatchdetails |  |
| Compliance | Get FV Patch Cve Details | GET | `/api/json/ncmcompliance/getVulnPatchCveDetails` | getfvpatchcvedetails |  |
| Config | List All Configurations | GET | `/api/json/ncmconfig/listAllConfigs` | listallconfigurations |  |
| Config | Get Device Changes | GET | `/api/json/v2/ncmconfig/getDevChanges` | getdevicechanges |  |
| Config | Get Current Configuration Files | GET | `/api/json/ncmconfig/getCurrentConfigFiles` | getcurrentconfigurationfiles |  |
| Config | Get Conflict Difference Details | GET | `/api/json/ncmconfig/getConflictDiffdetails` | getconflictdifferencedetails |  |
| Config | Get Latest StartupRunning Version | GET | `/api/json/ncmconfig/getStartupRunningVersion` | getlateststartuprunningversion |  |
| Config | Get Configuration File Summary | GET | `/api/json/ncmconfig/getConfigFileSummary` | getconfigurationfilesummary |  |
| Config | Get Configuration File Details | GET | `/api/json/ncmconfig/getConfigFileDetails` | getconfigurationfiledetails |  |
| Config | Execute Configuration Sync Action | POST | `/api/json/ncmconfig/exeConfigSyncAction` | executeconfigurationsyncaction | YES |
| Config | Add New Draft | POST | `/api/json/ncmconfig/exeNewDraft` | addnewdraft | YES |
| Config | Delete Draft | POST | `/api/json/ncmconfig/deleteDraft` | deletedraft | YES |
| Config | Get Version Details | GET | `/api/json/ncmconfig/getVersionDetails` | getversiondetails |  |
| Config | Authorize Unauthorize a Configuration Version | POST | `/api/json/ncmconfig/exeAuthorize` | authorizeunauthorizeaconfigurationversion | YES |
| Config | Set a Config Version as Baseline | POST | `/api/json/ncmconfig/exeSetasBaseLine` | setaconfigversionasbaseline | YES |
| Config | Get Device Drafts | GET | `/api/json/ncmconfig/getDevDrafts` | getdevicedrafts |  |
| Config | Get All Drafts | GET | `/api/json/ncmconfig/getAllDrafts` | getalldrafts |  |
| Config | Get Draft Details | GET | `/api/json/ncmconfig/getDraftDetails` | getdraftdetails |  |
| Config | Get the configuration diff details with previous version and baseline version | GET | `/api/json/ncmconfig/getConfigFileVersionDiff` | gettheconfigurationdiffdetailswithpreviousversionandbaselineversion |  |
| Config | Get only the config version details | GET | `/api/json/ncmconfig/getConfigVersionDetailsOnly` | getonlytheconfigversiondetails |  |
| Config | Get only the configuration content | GET | `/api/json/ncmconfig/getConfigFileContentOnly` | getonlytheconfigurationcontent |  |
| Configlets | List Configlet Groups | GET | `/api/json/ncmconfiglets/listConfigletGroup` | listconfigletgroups |  |
| Configlets | Get a Configlet Details | GET | `/api/json/ncmconfiglets/configletGroupPrereder` | getaconfigletdetails |  |
| Configlets | List Configlets Associated with Group | GET | `/api/json/ncmconfiglets/listConfigletsOfGroup` | listconfigletsassociatedwithgroup |  |
| Configlets | Add Configlet Group | POST | `/api/json/ncmconfiglets/addConfigletGroup` | addconfigletgroup | YES |
| Configlets | Edit Configlet Group | POST | `/api/json/ncmconfiglets/editConfigletGroup` | editconfigletgroup | YES |
| Configlets | Delete Configlet Group | POST | `/api/json/ncmconfiglets/deleteConfigletGroup` | deleteconfigletgroup | YES |
| Configlets | Create Configlet Regex | POST | `/api/json/ncmconfiglets/addNCMRegex` | createconfigletregex | YES |
| Configlets | Update Configlet Regex | POST | `/api/json/ncmconfiglets/addNCMRegex` | updateconfigletregex | YES |
| Configlets | Delete Configlet Regexes | POST | `/api/json/ncmconfiglets/deleteNCMRegex` | deleteconfigletregexes | YES |
| Configlets | Get Configlet Regex Details | GET | `/api/json/ncmconfiglets/ncmRegexPrerender` | getconfigletregexdetails |  |
| Configlets | List All Configlet Regexes | GET | `/api/json/ncmconfiglets/listAllNCMRegex` | listallconfigletregexes |  |
| Configlets | Add Programmable Configlet | POST | `/api/json/ncmconfiglets/addProConfiglets` | addprogrammableconfiglet | YES |
| Configlets | Update Programmable Configlet | POST | `/api/json/ncmconfiglets/addProConfiglets` | updateprogrammableconfiglet | YES |
| Configlets | List Programmable Configlet | GET | `/api/json/ncmconfiglets/listProConfiglets` | listprogrammableconfiglet |  |
| Configlets | Get Configlet Variables | POST | `/api/json/ncmconfiglets/getConfigletVariables` | getconfigletvariables | YES |
| Configlets | Programmable Configlet Execution Details | GET | `/api/json/ncmconfiglets/proConfigletsExecutionPrerender` | programmableconfigletexecutiondetails |  |
| Configlets | Get REST API Credentials | POST | `/api/json/ncmconfiglets/getRestAPICredentials` | getrestapicredentials | YES |
| Configlets | Get All REST Templates | GET | `/api/json/ncmconfiglets/getAllRESTTemplates` | getallresttemplates |  |
| Configlets | Get TEST Template Details | GET | `/api/json/ncmconfiglets/getRESTTemplateDetails` | gettesttemplatedetails |  |
| Configlets | Get All REST Configlets | GET | `/api/json/ncmconfiglets/getAllRESTOperations` | getallrestconfiglets |  |
| Configlets | Get REST Configlet Details | GET | `/api/json/ncmconfiglets/getRESTConfigletDetails` | getrestconfigletdetails |  |
| Configlets | Execute REST API | POST | `/api/json/ncmconfiglets/execAPI` | executerestapi | YES |
| Configlets | Execute REST Api and Get Result | POST | `/api/json/ncmconfiglets/execAPIAndGetResult` | executerestapiandgetresult | YES |
| Configlets | Get REST Object List from a device | POST | `/api/json/ncmconfiglets/getMKeyObjectList` | getrestobjectlistfromadevice | YES |
| Configlets | Retrieve REST Object Details | GET | `/api/json/ncmconfiglets/getMKeyObjectDetails` | retrieverestobjectdetails |  |
| Configlets | Get Associated REST Configlets | GET | `/api/json/ncmconfiglets/getRESTListActions` | getassociatedrestconfiglets |  |
| Configlets | Get REST Configlets History | GET | `/api/json/ncmconfiglets/getRESTConfigletHistory` | getrestconfigletshistory |  |
| Controllers | Add Edit Controller | POST | `/api/json/ncmcontrollers/addEditController` | addeditcontroller | YES |
| Controllers | Delete Controller | POST | `/api/json/ncmcontrollers/deleteController` | deletecontroller | YES |
| Controllers | Get Controller Details | GET | `/api/json/ncmcontrollers/getControllerDetails` | getcontrollerdetails |  |
| Controllers | Refresh Controller Inventory | POST | `/api/json/ncmcontrollers/refreshControllerInventory` | refreshcontrollerinventory | YES |
| Controllers | Get Controller Templates | GET | `/api/json/ncmcontrollers/getControllerTemplates` | getcontrollertemplates |  |
| Controllers | Get Controller Credential Fields | GET | `/api/json/ncmcontrollers/getControllerCredentialFields` | getcontrollercredentialfields |  |
| Controllers | List Controllers | GET | `/api/json/ncmcontrollers/listControllers` | listcontrollers |  |
| Dashboard | Get DashBoard Summary Mobile | GET | `/api/json/ncmdashboard/getDashboardSummaryMobile` | getdashboardsummarymobile |  |
| Dashboard | Get Configuration Conflict Status | GET | `/api/json/ncmdashboard/getConfigConflictStatus` | getconfigurationconflictstatus |  |
| Dashboard | Get Compliance Status | GET | `/api/json/ncmdashboard/getComplianceStatus` | getcompliancestatus |  |
| Enterprise | OPManager List Probes | GET | `/api/json/admin/listProbes` | opmanagerlistprobes |  |
| Enterprise | NCM List Probes | GET | `/api/json/enterprise/listProbes` | ncmlistprobes |  |
| EOL | Start EOL Data Sync Process | POST | `/api/json/ncmeol/startEolDataSyncProcess` | starteoldatasyncprocess | YES |
| EOL | Get EOL Last Updated Details | GET | `/api/json/ncmeol/getEolLastUpdatedDetails` | geteollastupdateddetails |  |
| EOL | Set EOL Periodic Update Time | POST | `/api/json/ncmeol/setEolPeriodicUpdateTime` | seteolperiodicupdatetime | YES |
| EOL | Get EOL Filter Details | GET | `/api/json/ncmeol/getEolFilterDetails` | geteolfilterdetails |  |
| EOL | Get EOL Details | GET | `/api/json/ncmeol/getEolDetails` | geteoldetails |  |
| EOL | Get EOL Dashboard Status | GET | `/api/json/ncmeol/getEolDashboardStats` | geteoldashboardstatus |  |
| EOL | Get EOL Summary | GET | `/api/json/ncmeol/getEolSummary` | geteolsummary |  |
| EOL | Get Upcoming EOL Devices | GET | `/api/json/ncmeol/getUpcomingEolDevices` | getupcomingeoldevices |  |
| EOL | Get Recently Expired EOL Devices | GET | `/api/json/ncmeol/getRecentlyExpiredEolDevices` | getrecentlyexpiredeoldevices |  |
| EOL | Get Replacement Available EOL devices | GET | `/api/json/ncmeol/getReplacementAvailableEolDevices` | getreplacementavailableeoldevices |  |
| EOL | Get EOL UnVerified Models | GET | `/api/json/ncmeol/getEolUnVerifiedModels` | geteolunverifiedmodels |  |
| EOL | Get Vendor Based EOL Supported Vendors | GET | `/api/json/ncmeol/getVendorBasedEolSupportedVendors` | getvendorbasedeolsupportedvendors |  |
| EOL | Get Vendor Based EOL Grid Data | GET | `/api/json/ncmeol/getVendorBasedEolGridData` | getvendorbasedeolgriddata |  |
| EOL | Get Vendor Based EOL Col Data | GET | `/api/json/ncmeol/getVendorBasedEolColData` | getvendorbasedeolcoldata |  |
| PAM | Configure Password Manager | POST | `/api/json/pam/configure` | configurepasswordmanager | YES |
| PAM | Generate Application Token | POST | `/api/json/pam/generateAppToken` | generateapplicationtoken | YES |
| PAM | Get Password Manager Settings | GET | `/api/json/pam/getSettings` | getpasswordmanagersettings |  |
| PAM | Sync Device Passwords from PAM | POST | `/api/json/pam/sync` | syncdevicepasswordsfrompam | YES |
| PAM | Delete PAM Integration | POST | `/api/json/pam/delete` | deletepamintegration | YES |
| PAM | Test PAM Connectivity | POST | `/api/json/pam/test` | testpamconnectivity | YES |
| PAM | Update PAM Integration Status | POST | `/api/json/pam/updatePAMStatus` | updatepamintegrationstatus | YES |
| PAM | Retrieve PAM Users | GET | `/api/json/pam/getUsers` | retrievepamusers |  |
| PAM | Schedule PAM Tasks | POST | `/api/json/pam/schedule` | schedulepamtasks | YES |
| PAM | Get PAM Task Details | GET | `/api/json/pam/getSchedule` | getpamtaskdetails |  |
| PAM | PAM Configuration Status | GET | `/api/json/pam/isPAMConfigured` | pamconfigurationstatus |  |
| PAM | Retrieve Sync Operations | GET | `/api/json/pam/getSyncTasks` | retrievesyncoperations |  |
| PAM | Retrieve Sync Operation Accounts | GET | `/api/json/pam/getSyncAccounts` | retrievesyncoperationaccounts |  |
| PAM | Retrieve Synced Resources | GET | `/api/json/pam/getSharedResources` | retrievesyncedresources |  |
| PAM | Retrieve Shared Accounts for Resource | GET | `/api/json/pam/getSharedAccounts` | retrievesharedaccountsforresource |  |
| Reports | Request To Update EOL Data | POST | `/api/json/ncmreports/requestToUpdateEOLEOSData` | requesttoupdateeoldata | YES |
| Reports | Firmware Vulnerabilities CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitiescsvxlsxreport |  |
| Reports | Firmware Vulnerabilities Exposed Devices CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitiesexposeddevicescsvxlsxreport |  |
| Reports | Firmware Vulnerabilities CVE CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitiescvecsvxlsxreport |  |
| Reports | Firmware Vulnerabilities History CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitieshistorycsvxlsxreport |  |
| Reports | Firmware Vulnerabilities Patches CSV XLSX Report | GET | `/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitiespatchescsvxlsxreport |  |
| Reports | Firmware Vulnerabilities Fix Trend CSV XLSX Report | GET | `/client/api/json/ncmreports/exportFVReport` | firmwarevulnerabilitiesfixtrendcsvxlsxreport |  |
| Reports | Hardware Inventory PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | hardwareinventorypdfreport |  |
| Reports | OS Version PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | osversionpdfreport |  |
| Reports | Device Model PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicemodelpdfreport |  |
| Reports | Device Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicestatuspdfreport |  |
| Reports | Device Management Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicemanagementstatuspdfreport |  |
| Reports | Conflict PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | conflictpdfreport |  |
| Reports | Device EOL PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | deviceeolpdfreport |  |
| Reports | Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | compliancepdfreport |  |
| Reports | Firmware Vulnerabilities Device PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilitiesdevicepdfreport |  |
| Reports | Firmware Vulnerabilities CVE PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilitiescvepdfreport |  |
| Reports | Firmware Vulnerabilities Version PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilitiesversionpdfreport |  |
| Reports | OS Version History PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | osversionhistorypdfreport |  |
| Reports | Device Credential Profiles PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicecredentialprofilespdfreport |  |
| Reports | Device Credentials PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicecredentialspdfreport |  |
| Reports | User Access PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | useraccesspdfreport |  |
| Reports | Configuration Upload Request PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | configurationuploadrequestpdfreport |  |
| Reports | User Audit PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | userauditpdfreport |  |
| Reports | Configuration Review PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | configurationreviewpdfreport |  |
| Reports | BackUp Status PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | backupstatuspdfreport |  |
| Reports | Config Changes PDF Reports | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | configchangespdfreports |  |
| Reports | Config Changes Trend PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | configchangestrendpdfreport |  |
| Reports | Custom PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | custompdfreport |  |
| Reports | Operation Audit PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | operationauditpdfreport |  |
| Reports | Device Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicecompliancepdfreport |  |
| Reports | Policy Compliance PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | policycompliancepdfreport |  |
| Reports | Config Diff PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | configdiffpdfreport |  |
| Reports | Custom Template Result PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | customtemplateresultpdfreport |  |
| Reports | Firmware Vulnerability and Patch PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilityandpatchpdfreport |  |
| Reports | Firmware Vulnerability Fix Trend PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilityfixtrendpdfreport |  |
| Reports | Firmware Vulnerability Fix Trend CVE PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | firmwarevulnerabilityfixtrendcvepdfreport |  |
| Reports | Device Vulnerability History PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | devicevulnerabilityhistorypdfreport |  |
| Reports | Discovery PDF Report | GET | `/api/json/ncmreports/NCMReportPDFGenerator` | discoverypdfreport |  |
| Reports | Hardware Inventory Report Data | GET | `/api/json/ncmreports/getNetworkInvReport` | hardwareinventoryreportdata |  |
| Reports | Firmware Inventory Pre Render | GET | `/api/json/ncmreports/getUserAccessReport` | firmwareinventoryprerender |  |
| Reports | Firmware Inventory Report Pre Render | GET | `/api/json/ncmreports/getFirmwareInvPrerender` | firmwareinventoryreportprerender |  |
| Reports | Configuration Report Pre Render | GET | `/api/json/ncmreports/getPCIReportPreRender` | configurationreportprerender |  |
| Reports | Firmware Inventory Report Data | GET | `/api/json/ncmreports/getFirmwareInvReport` | firmwareinventoryreportdata |  |
| Reports | Device Model Inventory Report Pre Render | GET | `/api/json/ncmreports/getDeviceModelInvPrerender` | devicemodelinventoryreportprerender |  |
| Reports | Device Model Inventory Report Data | GET | `/api/json/ncmreports/getDeviceModelInvReport` | devicemodelinventoryreportdata |  |
| Reports | Config Changes Report Data | GET | `/api/json/ncmreports/getConfigChangesReport` | configchangesreportdata |  |
| Reports | Config Changes Status Data | GET | `/api/json/ncmreports/getconfigChangesStatus` | configchangesstatusdata |  |
| Reports | Device Status Report Data | GET | `/api/json/ncmreports/getDeviceStatusReport` | devicestatusreportdata |  |
| Reports | Device MGMT Status Report Data | GET | `/api/json/ncmreports/getDeviceMgmtStatusReport` | devicemgmtstatusreportdata |  |
| Reports | Device Audit Report Pre Render | GET | `/api/json/ncmreports/getDeviceAuditPrerender` | deviceauditreportprerender |  |
| Reports | Device Audit Report Data | GET | `/api/json/ncmreports/getDeviceAuditReport` | deviceauditreportdata |  |
| Reports | Device Status Report Pre Render | GET | `/api/json/ncmreports/getDevStatusPrerender` | devicestatusreportprerender |  |
| Reports | Device MGMT Status Report Pre Render | GET | `/api/json/ncmreports/getDevMgmtStatusPrerender` | devicemgmtstatusreportprerender |  |
| Reports | Config Change Trend Report Data | GET | `/api/json/ncmreports/getConfigChangeTrendReport` | configchangetrendreportdata |  |
| Reports | Change Trend Report Data | GET | `/api/json/ncmreports/getChangeTrendReport` | changetrendreportdata |  |
| Reports | Firmware Inventory Inner Data | GET | `/api/json/ncmreports/getFirmwareInvInnerData` | firmwareinventoryinnerdata |  |
| Reports | Device Inventory inner Data | GET | `/api/json/ncmreports/getDeviceInvInnerData` | deviceinventoryinnerdata |  |
| Reports | Device Response | GET | `/api/json/ncmreports/getDevResponse` | deviceresponse |  |
| Reports | User Audit Report Data | GET | `/api/json/ncmreports/getUserAuditReport` | userauditreportdata |  |
| Reports | StartUp Running Conflict Report Pre Render | GET | `/api/json/ncmreports/getStarupRunningConflictPreRender` | startuprunningconflictreportprerender |  |
| Reports | Config Change Report Pre Render | GET | `/api/json/ncmreports/getConfigChangeReportPreRender` | configchangereportprerender |  |
| Reports | Config Change Trend Report Pre Render | GET | `/api/json/ncmreports/getConfigChangeTrendReportPreRender` | configchangetrendreportprerender |  |
| Reports | EOL EOS Report Pre Render | GET | `/api/json/ncmreports/getEOLEOSReportPreRender` | eoleosreportprerender |  |
| Reports | Compliance Report Pre Render | GET | `/api/json/ncmreports/getComplianceReportPreRender` | compliancereportprerender |  |
| Reports | User Access Report Pre Render | GET | `/api/json/ncmreports/getUserAccessReportPreRender` | useraccessreportprerender |  |
| Reports | Config Upload Req Report Pre Render | GET | `/api/json/ncmreports/getConfigUploadReqReportPreRender` | configuploadreqreportprerender |  |
| Reports | User Audit Report Pre Render | GET | `/api/json/ncmreports/getUserAuditReportPreRender` | userauditreportprerender |  |
| Reports | Send Report Mail | POST | `/api/json/ncmreports/sendReportMail` | sendreportmail | YES |
| Reports | Update EOL | POST | `/api/json/ncmreports/updateEOL` | updateeol | YES |
| Reports | Config Change Inner Data | GET | `/api/json/ncmreports/exeConfigChangeInnerData` | configchangeinnerdata |  |
| Reports | Firmware Vulnerability CVE Pre Render | GET | `/api/json/ncmreports/getFirmwareVulnerabilityCVERender` | firmwarevulnerabilitycveprerender |  |
| Reports | Firmware Vulnerability Device Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulDeviceReportRender` | firmwarevulnerabilitydevicereportprerender |  |
| Reports | Firmware Vulnerability CVE Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulCVEReportRender` | firmwarevulnerabilitycvereportprerender |  |
| Reports | Firmware Vulnerability Version Report Pre Render | GET | `/api/json/ncmreports/getFirmwareVulVersionReportRender` | firmwarevulnerabilityversionreportprerender |  |
| Reports | Firmware Vulnerability Patch Report Pre Render | GET | `/api/json/ncmreports/getFirmVulnPatchReportRender` | firmwarevulnerabilitypatchreportprerender |  |
| Reports | BackUp Status Report Data | GET | `/api/json/ncmreports/getBackupStatusReport` | backupstatusreportdata |  |
| Reports | BackUp Status Report Pre Render | GET | `/api/json/ncmreports/getBackupStatusReportRenderer` | backupstatusreportprerender |  |
| Reports | FV Fix Trend Report Pre Render | GET | `/api/json/ncmreports/getFvFixTrendReportPreRender` | fvfixtrendreportprerender |  |
| Reports | FV Fix Trend CVE Report Pre Render | GET | `/api/json/ncmreports/getFvFixTrendCveReportPreRender` | fvfixtrendcvereportprerender |  |
| Reports | FV Device Vuln History Report Pre Render | GET | `/api/json/ncmreports/getFvDeviceVulnHistoryReportPreRender` | fvdevicevulnhistoryreportprerender |  |
| Reports | OS version History Report Pre Render | GET | `/api/json/ncmreports/getOsVersionHistoryReportPreRender` | osversionhistoryreportprerender |  |
| Reports | Device Credential Profiles Report Pre Render | GET | `/api/json/ncmreports/getDeviceCredentialProfilesReportPreRender` | devicecredentialprofilesreportprerender |  |
| Reports | Device Credentials Report Pre Render | GET | `/api/json/ncmreports/getDeviceCredentialsReportPreRender` | devicecredentialsreportprerender |  |
| Reports | FV Daily Trend Data | GET | `/api/json/ncmreports/getFVDailyTrendData` | fvdailytrenddata |  |
| Reports | FV Daily Trend CVE Data | GET | `/api/json/ncmreports/getFVDailyTrendDataSubGrid` | fvdailytrendcvedata |  |
| Reports | FV Daily Trend Graph Data | GET | `/api/json/ncmreports/getFVDailyTrendGraphData` | fvdailytrendgraphdata |  |
| Reports | Device Vuln History Data | GET | `/api/json/ncmreports/getDeviceVulnHistory` | devicevulnhistorydata |  |
| Reports | Vuln Devices List Data | GET | `/api/json/ncmreports/getVulnDevicesList` | vulndeviceslistdata |  |
| Reports | OS version List Data | GET | `/api/json/ncmreports/getOsVersionsList` | osversionlistdata |  |
| Reports | OS Version History Data | GET | `/api/json/ncmreports/getOsVersionHistory` | osversionhistorydata |  |
| Reports | Device Credential Profiles Data | GET | `/api/json/ncmreports/getDeviceCredentialProfiles` | devicecredentialprofilesdata |  |
| Reports | Device Credentials Data | GET | `/api/json/ncmreports/getDeviceCredentials` | devicecredentialsdata |  |
| Reports | Devices And Columns Of Device Type | GET | `/api/json/ncmreports/getDevicesAndColumnsOfDevType` | devicesandcolumnsofdevicetype |  |
| Reports | Add Advance Report | POST | `/api/json/ncmreports/addAdvReport` | addadvancereport | YES |
| Reports | Edit Advance Report | POST | `/api/json/ncmreports/editAdvReport` | editadvancereport | YES |
| Reports | Delete Advance Report | POST | `/api/json/ncmreports/deleteAdvReport` | deleteadvancereport | YES |
| Reports | Get Advance Report Details | GET | `/api/json/ncmreports/getAdvReportDetails` | getadvancereportdetails |  |
| Reports | Get Advance Report List | GET | `/api/json/ncmreports/getAdvReportList` | getadvancereportlist |  |
| Reports | Export Advance Report | GET | `/api/json/ncmreports/exportAdvReport` | exportadvancereport |  |
| Reports | Get Advance Report Meta | GET | `/api/json/ncmreports/getAdvReportMeta` | getadvancereportmeta |  |
| Reports | Load Advance Report | GET | `/api/json/ncmreports/loadAdvReport` | loadadvancereport |  |
| Reports | Add New Custom Report | POST | `/api/json/ncmreports/addNewCustomReport` | addnewcustomreport | YES |
| Reports | Edit Custom Report | POST | `/api/json/ncmreports/editCustomReport` | editcustomreport | YES |
| Reports | Update Custom Report | POST | `/api/json/ncmreports/updateCustomReport` | updatecustomreport | YES |
| Reports | Show Custom Report Details | GET | `/api/json/ncmreports/showCustomReportDetails` | showcustomreportdetails |  |
| Reports | List Of Custom Report | GET | `/api/json/ncmreports/getListOfCustomReports` | listofcustomreport |  |
| Reports | Custom Report Column Name and Model | GET | `/api/json/ncmreports/getCustomReportColNameandModels` | customreportcolumnnameandmodel |  |
| Reports | Hardware Inventory CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | hardwareinventorycsvreport |  |
| Reports | OS Version CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | osversioncsvxlsxreport |  |
| Reports | Device Model CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | devicemodelcsvxlsxreport |  |
| Reports | Device Management Status CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | devicemanagementstatuscsvxlsxreport |  |
| Reports | Device Status CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | devicestatuscsvxlsxreport |  |
| Reports | Operation Audit CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | operationauditcsvxlsxreport |  |
| Reports | Conflict CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | conflictcsvxlsxreport |  |
| Reports | Configuration Change Annotation CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | configurationchangeannotationcsvxlsxreport |  |
| Reports | Device EOL CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | deviceeolcsvxlsxreport |  |
| Reports | Compliance CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | compliancecsvxlsxreport |  |
| Reports | User Access CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | useraccesscsvxlsxreport |  |
| Reports | User Audit CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | userauditcsvxlsxreport |  |
| Reports | Configuration Review CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | configurationreviewcsvxlsxreport |  |
| Reports | OS Version History CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | osversionhistorycsvxlsxreport |  |
| Reports | Device Credential Profiles CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | devicecredentialprofilescsvxlsxreport |  |
| Reports | Device Credentials CSV XLSX Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | devicecredentialscsvxlsxreport |  |
| Reports | BackUp Status CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | backupstatuscsvreport |  |
| Reports | Custom CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | customcsvreport |  |
| Reports | Custom Template Result CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | customtemplateresultcsvreport |  |
| Reports | Discovery CSV Report | GET | `/api/json/ncmreports/NCMReportCSVGenerator` | discoverycsvreport |  |
| Reports | Show Compliance Custom Details | GET | `/api/json/ncmreports/showComplianceCustomReportsDetails` | showcompliancecustomdetails |  |
| Reports | Hardware Inventory XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | hardwareinventoryxlsxreport |  |
| Reports | OS Version XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | osversionxlsxreport |  |
| Reports | Device Credential Profiles XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | devicecredentialprofilesxlsxreport |  |
| Reports | Device Credentials XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | devicecredentialsxlsxreport |  |
| Reports | Custom XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | customxlsxreport |  |
| Reports | BackUp Status XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | backupstatusxlsxreport |  |
| Reports | Custom Template Result XLSX Report | GET | `/api/json/ncmreports/NCMReportXLSGenerator` | customtemplateresultxlsxreport |  |
| Reports | CustomTemplate Result Text Report | GET | `/api/json/ncmreports/NCMReportTextGenerator` | customtemplateresulttextreport |  |
| Reports | Annotation Report Pre Render | GET | `/api/json/ncmreports/getAnnotationReportPreRender` | annotationreportprerender |  |
| Reports | Delete Custom Report | POST | `/api/json/ncmreports/deleteCustomReport` | deletecustomreport | YES |
| Reports | Get Device Audit Filter Details | GET | `/api/json/ncmreports/getDeviceAuditFilterDetails` | getdeviceauditfilterdetails |  |
| Reports | Get Backup Health Data | GET | `/api/json/ncmreports/getBackupHealthData` | getbackuphealthdata |  |
| Settings | List Block Exclude Criteria | GET | `/api/json/ncmsettings/listAllBlockExcludeCriteria` | listblockexcludecriteria |  |
| Settings | Primary Mail Setup Status | GET | `/api/json/ncmsettings/hasPrimaryMailSettings` | primarymailsetupstatus |  |
| Settings | Execute Schedule | POST | `/api/json/ncmsettings/runSchedule` | executeschedule | YES |
| Settings | Get Syslog Blocked Ips | GET | `/api/json/ncmsettings/getSysLogBlockedHosts` | getsyslogblockedips |  |
| Settings | Unblock Syslog Blocked Ips | POST | `/api/json/ncmsettings/removeSysLogBlocedHosts` | unblocksyslogblockedips | YES |
| Settings | List Configlets | GET | `/api/json/ncmsettings/listAllConfiglets` | listconfiglets |  |
| Settings | Add Flow Configlet | POST | `/api/json/ncmsettings/addFlowConfiglets` | addflowconfiglet | YES |
| Settings | Get List of Flow Configlets | GET | `/api/json/ncmsettings/addFlowConfigletsPreRender` | getlistofflowconfiglets |  |
| Settings | Get Flow Configlet Details | GET | `"http://localhost:8060/api/json/ncmsettings/getExportConfiglet` | getflowconfigletdetails |  |
| Settings | Get Configlet Execution History | GET | `/api/json/ncmsettings/listExecutionHistory` | getconfigletexecutionhistory |  |
| Settings | List All Schedules | GET | `/api/json/ncmsettings/allSchedules` | listallschedules |  |
| Settings | List All Show Commands | GET | `/api/json/ncmsettings/allshowCommands` | listallshowcommands |  |
| Settings | List Export Configuration Execution History | GET | `/api/json/ncmsettings/exportConfigs` | listexportconfigurationexecutionhistory |  |
| Settings | List All Pending Requests | GET | `/api/json/ncmsettings/pendingRequests` | listallpendingrequests |  |
| Settings | List All Approved Requests | GET | `/api/json/ncmsettings/approvedRequests` | listallapprovedrequests |  |
| Settings | List All Rejected Requests | GET | `/api/json/ncmsettings/rejectedRequests` | listallrejectedrequests |  |
| Settings | List Executable Approved Requests | GET | `/api/json/ncmsettings/getApprovedList` | listexecutableapprovedrequests |  |
| Settings | List Label | GET | `/api/json/ncmsettings/labelList` | listlabel |  |
| Settings | Get Schedule Execution History | GET | `/api/json/ncmsettings/getscheduleAudit` | getscheduleexecutionhistory |  |
| Settings | List All Credential Profiles | GET | `/api/json/ncmsettings/credProfList` | listallcredentialprofiles |  |
| Settings | Device CLI Configlet Result | GET | `/api/json/ncmsettings/detailedResult` | devicecliconfigletresult |  |
| Settings | Device REST Configlet Result | GET | `/api/json/ncmsettings/NCMPopulateRestConfigletExecDetails` | devicerestconfigletresult |  |
| Settings | List All SSH Key Profiles | GET | `/api/json/ncmsettings/listNCMSSHKeys` | listallsshkeyprofiles |  |
| Settings | Associate Credentials | POST | `/api/json/ncmsettings/assocCredential` | associatecredentials | YES |
| Settings | Test Credentials | GET | `/api/json/ncmsettings/saveandTestResult` | testcredentials | YES |
| Settings | Edit Configlet | POST | `/api/json/ncmsettings/updateConfiglet` | editconfiglet | YES |
| Settings | Add Configlet | POST | `/api/json/ncmsettings/updateConfiglet` | addconfiglet | YES |
| Settings | Get SNMP Profile List | GET | `/api/json/ncmsettings/getSNMPProfiles` | getsnmpprofilelist |  |
| Settings | List Supported Vendors | GET | `/api/json/ncmsettings/vendorList` | listsupportedvendors |  |
| Settings | Get Device Type for Vendor | GET | `/api/json/ncmsettings/deviceType` | getdevicetypeforvendor |  |
| Settings | Check DNS Resolution Status | POST | `/api/json/ncmsettings/checkDNSName` | checkdnsresolutionstatus | YES |
| Settings | Ping Device | POST | `/api/json/ncmsettings/pingCheck` | pingdevice | YES |
| Settings | Get Associated Credential | POST | `/api/json/ncmsettings/getCredentials` | getassociatedcredential | YES |
| Settings | Add Credential Profile | POST | `/api/json/ncmsettings/addSharedProfile` | addcredentialprofile | YES |
| Settings | Get Credetial Profile Info | GET | `/api/json/ncmsettings/credentialPreRenders` | getcredetialprofileinfo |  |
| Settings | Edit Credential Profile | POST | `/api/json/ncmsettings/updateSharedProfile` | editcredentialprofile | YES |
| Settings | Get Configlet Pre Execution Details | GET | `/api/json/ncmsettings/exeTemplatePreRenders` | getconfigletpreexecutiondetails |  |
| Settings | Get Configlet Details | GET | `/api/json/ncmsettings/configletPreRenders` | getconfigletdetails |  |
| Settings | Delete Schedule Audit | POST | `/api/json/ncmsettings/deleteScheduleAudit` | deletescheduleaudit | YES |
| Settings | Delete Credential Profile | POST | `/api/json/ncmsettings/deleteCredentials` | deletecredentialprofile | YES |
| Settings | Add Label | POST | `/api/json/ncmsettings/addLabel` | addlabel | YES |
| Settings | Get Command Details | GET | `/api/json/ncmsettings/commandPreRender` | getcommanddetails |  |
| Settings | List All Sysoids | GET | `/api/json/ncmsettings/allSysOID` | listallsysoids |  |
| Settings | Execute Configlet | POST | `/api/json/ncmsettings/execConfiglet` | executeconfiglet | YES |
| Settings | Execute Flow Configlet | POST | `/api/json/ncmsettings/exportFlowConfig` | executeflowconfiglet | YES |
| Settings | CLI Configlet Execution Summary | GET | `/api/json/ncmsettings/detailedExecResult` | cliconfigletexecutionsummary |  |
| Settings | Get Server Settings | GET | `/api/json/ncmsettings/serverSettings` | getserversettings |  |
| Settings | Edit Server Settings | POST | `/api/json/ncmsettings/updateServerSettings` | editserversettings | YES |
| Settings | List Line Exclude Criteria | GET | `/api/json/ncmsettings/excludeCriteria` | listlineexcludecriteria |  |
| Settings | Get Device Template Details | GET | `/api/json/ncmsettings/getDeviceTemplateDetails` | getdevicetemplatedetails |  |
| Settings | Get SNMP Trap Settings | GET | `/api/json/ncmsettings/snmpTrapSettingsPreRender` | getsnmptrapsettings |  |
| Settings | Get Custom Column | GET | `/api/json/ncmsettings/getCustColumns` | getcustomcolumn |  |
| Settings | Get NCM Diff Limit | GET | `/api/json/ncmsettings/getNCMDiffLimit` | getncmdifflimit |  |
| Settings | Delete Device Template | POST | `/api/json/ncmsettings/deleteDeviceTemplate` | deletedevicetemplate | YES |
| Settings | Get SSH Settings | GET | `/api/json/ncmsettings/getSSHSettings` | getsshsettings |  |
| Settings | Get SCP Server Settings | GET | `/api/json/ncmsettings/getSCPDetails` | getscpserversettings |  |
| Settings | Edit SCP Server Settings | POST | `/api/json/ncmsettings/updateSCPDetails` | editscpserversettings | YES |
| Settings | Edit SSH Settings | POST | `/api/json/ncmsettings/updateSSHSettings` | editsshsettings | YES |
| Settings | Get Nipper Execution Result | GET | `/api/json/ncmsettings/getNipperDetailedExecResult` | getnipperexecutionresult |  |
| Settings | Add Discovered Devices | POST | `/api/json/ncmsettings/addDiscoveredResources` | adddiscovereddevices | YES |
| Settings | Get Discovery Status | GET | `/api/json/ncmsettings/getDiscoveryStatus` | getdiscoverystatus |  |
| Settings | Get Discovery Detailed Report | GET | `/api/json/ncmsettings/getDiscoveryDetails` | getdiscoverydetailedreport |  |
| Settings | Get ResourceIds for IPAddresses | GET | `/api/json/ncmsettings/getResourceIdsForIps` | getresourceidsforipaddresses |  |
| Settings | Get Discovery Summary | GET | `/api/json/ncmsettings/getDiscoverySummary` | getdiscoverysummary |  |
| Settings | Get Non Inventoried Devices | GET | `/api/json/ncmsettings/getNCMNonInventoriedDevices` | getnoninventorieddevices |  |
| Settings | Get Probe Status | GET | `/api/json/ncmsettings/ncmeeGetProbeStatus` | getprobestatus |  |
| Settings | List All Probes | GET | `/api/json/ncmsettings/ncmeeListProbes` | listallprobes |  |
| Settings | Get ProbeId For Device | GET | `/api/json/ncmsettings/ncmeeGetProbeForDevice` | getprobeidfordevice |  |
| Settings | Get Probe Details for Device | GET | `/api/json/ncmsettings/ncmeeGetProbeDetailsForDevice` | getprobedetailsfordevice |  |
| Settings | Get Personality Vendor List | GET | `/api/json/ncmsettings/getNewDeviceTemplate` | getpersonalityvendorlist |  |
| Settings | Get Device Template Name | GET | `/api/json/ncmsettings/getDeviceTemplateName` | getdevicetemplatename |  |
| Settings | Sync Service Now Devices | POST | `/api/json/ncmsettings/syncServiceNowDevicesWithNCM` | syncservicenowdevices | YES |
| Settings | List All Vendors | GET | `/api/json/ncmsettings/vendorMap` | listallvendors |  |
| Settings | Vendorwise Configlets | GET | `/api/json/ncmsettings/getConfiglet` | vendorwiseconfiglets |  |
| Settings | Vendorwise Devices | GET | `/api/json/ncmsettings/getDevicesforVendor` | vendorwisedevices |  |
| Settings | Add Device | POST | `/api/json/ncmsettings/addDevice` | adddevice | YES |
| Tags | Get All Credential Rules | GET | `/api/json/ncmtags/getAllCredentialRules` | getallcredentialrules |  |
| Tags | Render Credentials Rule | GET | `/api/json/ncmtags/renderCredentialsRule` | rendercredentialsrule |  |
| Tags | Get Credential Rule Audit | GET | `/api/json/ncmtags/getCrRuleAudit` | getcredentialruleaudit |  |
| Tags | Delete Credential Rule Audit | POST | `/api/json/ncmtags/deleteCrRuleAudit` | deletecredentialruleaudit | YES |
| Tags | Get Tag Details | GET | `/api/json/ncmtags/tagPreRenders` | gettagdetails |  |
| Tags | Retrieve Tags Details | GET | `/api/json/ncmtags/tagsList` | retrievetagsdetails |  |
| Tags | List All Tags | GET | `/api/json/ncmtags/listAllTags` | listalltags |  |
| Tags | Update Tag Custom Columns | POST | `/api/json/ncmtags/updateTagCustomColumnDetails` | updatetagcustomcolumns | YES |
| Tags | List Tag Devices | GET | `/api/json/ncmtags/listTagDevices` | listtagdevices |  |
| Tags | List Tag Configlets | GET | `/api/json/ncmtags/listTagConfiglets` | listtagconfiglets |  |
| Tags | List Tag Schedules | GET | `/api/json/ncmtags/listTagSchedules` | listtagschedules |  |
| Tags | List Tag Policies | GET | `/api/json/ncmtags/listTagPolicies` | listtagpolicies |  |
| Tags | List Tag Device Groups | GET | `/api/json/ncmtags/listTagDGs` | listtagdevicegroups |  |
| Tags | List Tag Notifications | GET | `/api/json/ncmtags/listTagNotifications` | listtagnotifications |  |
| Tags | List Tag Credentials | GET | `/api/json/ncmtags/listTagCredentials` | listtagcredentials |  |
| Tags | List Tag SSH Keys | GET | `/api/json/ncmtags/listTagSSHKeys` | listtagsshkeys |  |
| Tags | List Tag Users | GET | `/api/json/ncmtags/listTagUsers` | listtagusers |  |
| Tags | Get Tag Custom Columns | GET | `/api/json/ncmtags/getTagCustomColumnDetails` | gettagcustomcolumns |  |
| Tags | Associate Tag to Resource | POST | `/api/json/ncmtags/associateTagtoResource` | associatetagtoresource | YES |
| Tags | Retrieve Tag Name | GET | `/api/json/ncmtags/getTagName` | retrievetagname |  |
