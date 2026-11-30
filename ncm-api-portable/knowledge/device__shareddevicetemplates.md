# Shared Device Templates — NCM REST API

- Category: Device
- Endpoint: sharedDeviceTemplates
- Method: GET
- Path: /api/json/ncmdevice/sharedDeviceTemplates
- Anchor: shareddevicetemplates
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#shareddevicetemplates

## Description

This API retrieves basic information for shared device templates. For each shared template, it returns details such as the tested build version, device template name, description, operating system type, vendor name, template XML file, the user or team who shared it, a unique record ID, and the date and time the template was added. The record ID will be used to import/export a particular shared template using importSharedTemplate and exportSharedTemplate APIs.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/sharedDeviceTemplates?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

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
