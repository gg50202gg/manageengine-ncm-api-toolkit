# Update Device System Information — NCM REST API

- Category: Device
- Endpoint: updateDevSysInfo
- Method: POST
- Path: /api/json/ncmdevice/updateDevSysInfo
- Anchor: updatedevicesysteminformation
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicesysteminformation

## Description

This API provides a way to manually update key attributes for multiple network devices, similar to the updateDevSummary API. With updateDevSysInfo, you can modify details such as Series, Model, OS Type, OS Version, System Description, System Location, System Contact, custom column values, End of Sale Date, and End of Support Date.
Key differences from updateDevSummary API:
- Enables bulk updates, allowing the same values to be applied to multiple devices at once.
- Devices are identified by their IP addresses instead of RESOURCEIDs.
- Only the required fields can be updated; not all parameters are mandatory.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/updateDevSysInfo?IPADDRESSES=["192.168.XX.XXX","192.168.XX.XXX"]&apiKey=********&SERIES="CiscoSeries"&ENDOFSALEDATE="09-Dec-2017"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IPADDRESSES | JSONArray | yes | IPAddress |
| OSVERSION | - | No | OS Version |
| OSTYPE | - | No | OS Type |
| MODEL | - | No | Model |
| SERIES | - | No | Series |
| SYSTEMDESCRIPTION | - | No | System Description |
| SYSTEMLOCATION | - | No | System Location |
| SYSTEMCONTACT | - | No | System Contact |
| COLUMNNAME1 | - | No | Custom Column Name 1 |
| COLUMNNAME2 | - | No | Custom Column Name 2 |
| COLUMNNAME3 | - | No | Custom Column Name 3 |
| ENDOFSALEDATE | - | No | End of Sale Date - Date Format should be DD-Mmm-YYYY |
| ENDOFSUPPORTDATE | - | No | End of Support Date - Date Format should be DD-Mmm-YYYY |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Device system information is updated successfully",
  "isSuccess": true
}
```
