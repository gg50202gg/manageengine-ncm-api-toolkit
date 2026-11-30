# Get Rule Compliance Details v1 — NCM REST API

- Category: Compliance
- Endpoint: getRuleCompliancesV1
- Method: GET
- Path: /api/json/ncmcompliance/getRuleCompliances
- Anchor: getrulecompliancedetailsv1
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulecompliancedetailsv1

## Description

Returns list of rules along with it's compliance status for a given policy of a device

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleCompliances?apiKey=********&resPolicyId=101&compliant=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resPolicyId | long | yes | Unique identifier of the resource and policy mapping |
| severity | - | No | Filters data based on the violation severity of the rule |
| compliant | boolean | No | Boolean value used to filter rules based on compliance status value is compliant or violated |
| details | boolean | No | Unused param |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 901,
            "cell": [
                901,
                "Test rule",
                "[NA]",
                "test description",
                "CRITICAL",
                "Click to view",
                "Click to view",
                "-1L",
                8,
                false
            ]
        }
    ]
}
```
