# Get Policy Result Data — NCM REST API

- Category: Compliance
- Endpoint: getCompliancePolicyResult
- Method: GET
- Path: /api/json/ncmcompliance/getCompliancePolicyResult
- Anchor: getpolicyresultdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicyresultdata

## Description

Returns a list of data containing compliance results of all the resources that are associated to the policy for all the rules that are associated to the policy

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCompliancePolicyResult?apiKey=********&POLICY_ID=301&COMP_STATUS=VIOLATION,COMPLIANT
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| SEVERITY | - | No | String separated by comma indicating the severities based on which the data will be filtered |
| COMP_STATUS | - | No | String separated by comma indicating the compliance status based on which the data will be filtered |
| DEVICE_NAME | - | No | Hostname of the device used for filter |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "statusMsg": "Policy result data retrieval success",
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
            "IpAddress": "10.A.B.C",
            "violationPercent": 100,
            "id": "8",
            "compliantPercent": 0,
            "Device Name": "ncmd-AAA-B",
            "isEmptyData": false
        }
    ],
    "isSuccess": true
}
```
