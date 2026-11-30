# Get Resource Policy Information — NCM REST API

- Category: Compliance
- Endpoint: getResPolicyInfo
- Method: GET
- Path: /api/json/ncmcompliance/getResPolicyInfo
- Anchor: getresourcepolicyinformation
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getresourcepolicyinformation

## Description

Returns all the details related to the specific resource and policy from snapshot

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getResPolicyInfo?apiKey=********&snapType=ConfigResCompliance&resPolicyId=605
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| snapType | - | No | Snapshot Name |
| resPolicyId | long | No | Unique identifier of the resource and policy mapping |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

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
... (369 lines total)
```
