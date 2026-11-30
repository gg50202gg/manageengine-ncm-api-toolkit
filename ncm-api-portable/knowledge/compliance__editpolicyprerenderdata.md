# Edit Policy Prerender Data — NCM REST API

- Category: Compliance
- Endpoint: getPolicyPreRenders
- Method: GET
- Path: /api/json/v2/ncmcompliance/getPolicyPreRenders
- Anchor: editpolicyprerenderdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editpolicyprerenderdata

## Description

Returns all the prerender data for edit operations of policy

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/getPolicyPreRenders?apiKey=********&COMPPOLICY_ID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| COMPPOLICY_ID | long | No | Unique identifier of the policy |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
 "editPolicy": {
    "resourceAssociationDetails": {
      "deviceAssociationDetails": {
        "deviceFilterId": 602,
        "selectedDeviceIds": [8],
        "selectedDeviceList": [
          { "name": "ncmd-LLL-K", "ID": "8" }
        ]
      }
    },
    "policyDetails": {
      "policyId": 301,
      "policyName": "Test policy",
      "policyDesc": "test description",
      "isStandard": false,
      "isDistributed": false,
      "isDisabled": false,
      "isRestricted": false,
      "autoRemediate": false,
      "configType": "RUNNING",
      "violationCriteria": "ANY_FAILURE"
    },
    "autoRemResourceAssociationDetails": {},
    "ruleGroupRuleAssociationDetails": {
      "selectedRuleGroupIds": [302],
      "selectedRuleIds": [901],
      "selectedRuleGroupList": [
        { "name": "Test rule group", "ID": "302" }
      ],
      "selectedRuleList": [
        { "name": "Test rule", "ID": "901" }
      ],
      "availableRuleGroupList": [
        { "name": "Test RG 2", "ID": "303" },
        { "name": "Test Rule group", "ID": "305" }
      ],
      "availableRuleList": [
        { "name": ".clone", "ID": "902" },
        { "name": "Test compliance rule", "ID": "904" }
      ]
    },
    "availableResourceDetails": {
      "availableDeviceGroupList": [
        { "name": "All Devices Group", "ID": "1" },
        { "name": "Backup Failure Group", "ID": "4" },
        { "name": "CiscoRouter Group", "ID": "2" },
        { "name": "CiscoSwitch Group", "ID": "3" }
      ],
      "availableDeviceList": [
        { "name": "192.A.B.C", "ID": "3" }
      ]
    }
  }
}
```
