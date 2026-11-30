# Device Summary — NCM REST API

- Category: Device
- Endpoint: devSummary
- Method: GET
- Path: /api/json/ncmdevice/devSummary
- Anchor: devicesummary
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicesummary

## Description

Provides a summary of device details including basic info, hardware specs, OS and model, configuration details with conflict status, compliance status, credential status, supported templates of the device's vendor, interface details, recent operation status, and export links for reports. Useful for monitoring, management, and audit of a specific device.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/devSummary?apiKey=********&snapType=NCMDevice&deviceid=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | No | Resource id of the device |
| ip | - | No | IPAddress of the device |
| snapType | - | No | Snapshot Name @Internal: This parameter is intended for internal use to support loading the GUI with multiple tabs. The value should be set as NCMDevice, which provides metadata necessary for the internal GUI rendering framework. Its NOT A MANDATORY param. |

## Sample response (HTTP 200)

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
... (597 lines total)
```
