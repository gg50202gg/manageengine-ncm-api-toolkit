# Update Host Using SNMP — NCM REST API

- Category: Device
- Endpoint: updateHostUsingSNMP
- Method: POST
- Path: /api/json/ncmdevice/updateHostUsingSNMP
- Anchor: updatehostusingsnmp
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatehostusingsnmp

## Description

This API enables bulk updating of device hostnames using SNMP. By default, it attempts to update the hostname for each selected device using its associated SNMP credential profile. If the update fails or no profile is associated with a device, the API will sequentially retry the update using other specified SNMP profiles. As the API processes multiple profiles and includes retry attempts, there may be a delay in completing hostname updates across all selected devices.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/updateHostUsingSNMP?apiKey=********&ComponentSelection=SpecificDevice&SELECTEDDEVICES=[301,305,309]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICEGROUPSELECTION | long | No | ID of the device group. |
| SELECTEDDEVICES | JSONArray | No | Resource ids of the devices - This param is required when ComponentSelection is set to SpecificDevice |
| SELECTEDPROFILES | JSONArray | No | Selected Profiles - This param is not a mandatory param, but you can pass a list of profile names to be used for retrying the update of hostnames in case of failures. |
| ComponentSelection | - | yes | Component Selection - This value can be either DeviceGroup or SpecificDevice. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Hostname updation initiated successfully.","isSuccess":true}
```
