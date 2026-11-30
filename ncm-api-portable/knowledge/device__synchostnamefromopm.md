# Sync Hostname From OPM — NCM REST API

- Category: Device
- Endpoint: syncHostnameFromOPM
- Method: POST
- Path: "http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM
- Anchor: synchostnamefromopm
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#synchostnamefromopm

## Description

This API is available exclusively for OPM and OPMPlus editions where NCM acts as an add-on product. It enables bulk updating of NCM device hostnames using the hostnames from OPM.

## Example URL

```
"http://localhost:8060/api/json/ncmdevice/syncHostnameFromOPM?apiKey=********&ComponentSelection="SpecificDevice"&SELECTEDDEVICES=[301,305,309]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ComponentSelection | - | yes | Component Selection - This value can be either DeviceGroup or SpecificDevice. |
| DEVICEGROUPSELECTION | long | No | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. |
| SELECTEDDEVICES | JSONArray | No | Resource ids of the devices - This param is required when ComponentSelection is set to SpecificDevice |

## Sample response (HTTP 200)

```json
{"statusMsg":"Host Name sync from OpM initiated successfully.","isSuccess":true}
```
