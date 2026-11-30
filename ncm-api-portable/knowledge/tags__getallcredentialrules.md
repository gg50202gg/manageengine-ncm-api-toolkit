# Get All Credential Rules — NCM REST API

- Category: Tags
- Endpoint: getAllCredentialRules
- Method: GET
- Path: /api/json/ncmtags/getAllCredentialRules
- Anchor: getallcredentialrules
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#getallcredentialrules

## Description

Retrieves a paginated list of Credential Rules available in NCM. This endpoint is typically used to populate a grid or table view in the UI. The response includes both the Credential Rule data and pagination metadata.

## Example URL

```
http://localhost:8060/api/json/ncmtags/getAllCredentialRules?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "headers": [
        {
            "hidden": true,
            "displayName": "",
            "name": "id"
        },
        {
            "displayName": "webclient.ncm.credRule.ruleOrder",
            "name": "RULE_ORDER",
            "width": "5"
        },
        {
            "formatter": "cellValueEscapeFormat",
            "displayName": "webclient.admin.alarmesc.RuleName",
            "classes": "pointer",
            "name": "RULENAME",
            "width": "15"
        },
        {
            "formatter": "formatCredRuleCriteria",
            "displayName": "webclient.opm.group.create.step2",
            "classes": "pointer",
            "name": "CRITERIA",
            "width": "50"
        },
        {
            "hidden": true,
            "displayName": "",
            "classes": "pointer",
            "name": "DEVICE_CRI_TYPE"
        },
        {
            "hidden": true,
            "displayName": "",
            "name": "STATUS"
        },
        {
            "displayName": "opu.common.PROTOCOL",
            "classes": "pointer",
            "name": "PROTOCOL_NAME",
            "width": "10"
        },
        {
            "formatter": "cellValueEscapeFormat",
            "displayName": "ncm.acd.Profile_Name",
            "classes": "pointer",
            "name": "PROFILENAME",
            "width": "10"
        },
        {
            "formatter": "formatCredRuleAction",
            "displayName": "webclient.action.actions",
            "classes": "pointer",
            "name": "ACTION",
            "width": "10"
        }
    ],
    "colCount": 6,
    "gridId": "CredentialRules",
... (92 lines total)
```
