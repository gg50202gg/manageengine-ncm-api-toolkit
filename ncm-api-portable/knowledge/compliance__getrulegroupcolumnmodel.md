# Get Rule Group Column Model — NCM REST API

- Category: Compliance
- Endpoint: getColModelForRuleGroup
- Method: GET
- Path: /api/json/ncmcompliance/getColModelForRuleGroup
- Anchor: getrulegroupcolumnmodel
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupcolumnmodel

## Description

Returns the complete column model data for a given rule group based the severity and compliance status

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getColModelForRuleGroup?apiKey=********&POLICY_ID=301&RULE_GROUP_ID=201&COMP_STATUS=VIOLATION,COMPLIANT
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| RULE_GROUP_ID | long | yes | Unique identifier of the rule group |
| SEVERITY | - | No | String separated by comma indicating the severities based on which the data will be filtered |
| COMP_STATUS | - | No | String separated by comma indicating the compliance status based on which the data will be filtered |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "dataUrl": "",
    "identifier": ".opmGraph-details.ncm_table_ui",
    "listcolNamesList": "",
    "colModelList": [
        {
            "search": false,
            "hidden": true,
            "displayName": "id",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "id",
            "width": 0,
            "index": "id",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "displayName": "Device Name",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Device Name",
            "width": 150,
            "index": "Device Name",
            "sortable": false
        },
        {
            "formatter": "compPolicyPercentageFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Total Rule Results",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "Total Rule Result",
            "width": 300,
            "index": "Total Rule Result",
            "sortable": false
        },
        {
            "search": false,
            "hidden": true,
            "displayName": "IpAddress",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "IpAddress",
            "width": 0,
            "index": "IpAddress",
            "sortable": false
        },
        {
            "formatter": "compRuleResultFormatter",
            "search": false,
            "hidden": false,
            "displayName": "Test rule",
            "classes": "pointer",
... (94 lines total)
```
