# Edit Configlet — NCM REST API

- Category: Settings
- Endpoint: updateConfiglet
- Method: POST
- Path: /api/json/ncmsettings/updateConfiglet
- Anchor: editconfiglet
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editconfiglet

## Description

Updates the existing configlet template with changes if any

## Example URL

```
http://localhost:8060/api/json/ncmsettings/updateConfiglet?apiKey=********&TEMPLATE_ID=6&DESCRIPTION=Enable%20Change%20Detection&CONTENTS=enable%20change%20detection&TEMPLATE_TYPE=COMMAND_LINE_MODE&NAME=Alaxala_Enable_Change_Detection&DEVICETEMPLATEID=63&VENDOR_NAME=Alaxala&TAG_ID=10&BACKUP_BEFORE_TEMPLATE=false&BACKUP_AFTER_TEMPLATE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DESCRIPTION | - | No | Purpose of configlet |
| CONTENTS | String | No | Configlet script which needs to applied on network devices |
| TEMPLATE_TYPE | - | yes | Type of configlet script. It can be one of the following: 1. COMMAND_LINE_MODE - It is a simple "Script Execution Mode" configlet. Provide content the same way it is applied on a network device. 2. ADVANCED_COMMAND_LINE_MODE - In this mode, you can set timeout, delay, command prompts, and also configure conditional configlet execution. 3. TFTP_FILE_TRANSFER_MODE - As the name suggests, the content is uploaded as a file to the target network device. |
| TEMPLATE_ID | long | No | Unique Id of the configlet which you need to edit. It is mandatory for updating an existing configlet |
| BACKUP_BEFORE_TEMPLATE | boolean | No | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations before applying the configlet on device. |
| BACKUP_AFTER_TEMPLATE | boolean | No | Since Configlet is used to make changes on network device, If this param is set as 'true', we backup the configurations after applying the configlet on device |
| NAME | - | No | Name of the Configlet |
| DEVICETEMPLATEID | long | No | ID of the device template to which the configlet needs to be associated, so that the configlet will be available in device snapshot page |
| VENDOR_NAME | - | No | Name of the vendor to which this configlet is applicable |
| TAG_ID | long | No | ID of the tag to which this configlet is associated |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Custom template Upload Image to Switch created successfully",
  "isSuccess": true
}
```
