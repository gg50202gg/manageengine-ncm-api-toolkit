# Get Compliance Tree JSON Data — NCM REST API

- Category: Compliance
- Endpoint: getCompTreeData
- Method: GET
- Path: /api/json/ncmcompliance/getCompTreeData
- Anchor: getcompliancetreejsondata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancetreejsondata

## Description

Returns complete JSONObject of compliance policy tree data for every policy standards along with favourites, custom and all policies

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCompTreeData?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "data": [
        {
            "data": {
                "isCompCheckDone": false,
                "isStandard": false,
                "isCompCheckInProgress": false,
                "isDeviceAssociated": false,
                "isDisabled": false,
                "complianceState": "COMP_CHECK_NOT_DONE",
                "isFavourite": true,
                "isRestricted": false
            },
            "id": "policyGroup_FAVOURITE",
            "text": "Favourites (0)"
        },
        {
            "data": {
                "isCompCheckDone": false,
                "isStandard": false,
                "isCompCheckInProgress": false,
                "isDeviceAssociated": false,
                "isDisabled": false,
                "complianceState": "COMP_CHECK_NOT_DONE",
                "isFavourite": false,
                "isRestricted": false
            },
            "children": [
                {
                    "data": {
                        "isCompCheckDone": false,
                        "isStandard": false,
                        "isCompCheckInProgress": false,
                        "isDeviceAssociated": false,
                        "isDisabled": false,
                        "complianceState": "COMP_CHECK_NOT_DONE",
                        "isFavourite": false,
                        "isRestricted": false
                    },
                    "children": [
                        {
                            "data": {
                                "isCompCheckDone": false,
                                "isStandard": false,
                                "isCompCheckInProgress": false,
                                "isDeviceAssociated": false,
                                "isDisabled": false,
                                "complianceState": "COMP_CHECK_NOT_DONE",
                                "isFavourite": false,
                                "isRestricted": false
                            },
                            "id": "policyGroup_ALL_policy_301_rule_901",
                            "text": "Test rule"
                        }
                    ],
                    "id": "policyGroup_ALL_policy_301",
                    "text": "Test policy (1)"
                }
            ],
            "id": "policyGroup_ALL",
... (168 lines total)
```
