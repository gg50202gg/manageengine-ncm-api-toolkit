# Get Rule Group Result Data — NCM REST API

- Category: Compliance
- Endpoint: getComplianceRuleGroupResult
- Method: GET
- Path: /api/json/ncmcompliance/getComplianceRuleGroupResult
- Anchor: getrulegroupresultdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupresultdata

## Description

Returns a list of data containing compliance results of all the resources that are associated to the policy for all the rules that are associated to the rule group

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getComplianceRuleGroupResult?apiKey=********&POLICY_ID=301&RULE_GROUP_ID=201&COMP_STATUS=VIOLATION,COMPLIANT
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| RULE_GROUP_ID | long | yes | Unique identifier of the rule group |
| SEVERITY | - | No | String separated by comma indicating the severities based on which the data will be filtered |
| COMP_STATUS | - | No | String separated by comma indicating the compliance status based on which the data will be filtered |
| DEVICE_NAME | - | No | Hostname of the device used for filter |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": 1,
    "page": 1,
    "rows": [
        {
            "attentionPercent": 0,
            "notRequiredPercent": 0,
            "Test rule": {
                "compResult": "VIOLATION",
                "isCompCheckRunning": false,
                "isManualReviewRequired": false,
                "ruleId": 901
            },
            "isDeviceAssociated": true,
            "IpAddress": "10.D.C.B",
            "violationPercent": 100,
            "id": "8",
            "compliantPercent": 0,
            "Device Name": "ncmd-HHH-J",
            "isEmptyData": false
        }
    ],
    "message": "Rule group result data successfully retrieved",
    "isSuccess": true
}
```
