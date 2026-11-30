# Get Compliance Details v1 — NCM REST API

- Category: Compliance
- Endpoint: getComplianceDetailsV1
- Method: GET
- Path: /api/json/ncmcompliance/getComplianceDetails
- Anchor: getcompliancedetailsv1
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancedetailsv1

## Description

Returns complete list of devices with each of its associated policy along with its compliance status counts which include compliant, violation and not applicable counts

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getComplianceDetails?apiKey=********&hideStandard=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| compolicyId | long | No | Unique identifier of the policy |
| resourceId | long | No | Unique identifier of the device |
| status | - | No | Used to filter data based on compliance status |
| hideStandard | boolean | No | Boolean value indicating if standard items are to be hidden in the result data |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 604,
            "cell": [
                604,
                "ncmd-u22-1",
                "Test compliance policy",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        },
        {
            "id": 605,
            "cell": [
                605,
                "ncmd-u22-1",
                ".clone",
                false,
                1,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                false,
                8,
                ""
            ]
        },
        {
            "id": 602,
            "cell": [
                602,
                "ncmd-u22-1",
                "Test policy",
                true,
                0,
                0,
                0,
                0,
                "2025-11-19 15:01:16.194",
                true,
                8,
                ""
            ]
        }
    ]
}
```
