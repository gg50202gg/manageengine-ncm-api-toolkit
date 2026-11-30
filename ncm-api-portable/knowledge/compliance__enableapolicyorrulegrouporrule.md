# Enable a Policy or Rule Group or Rule — NCM REST API

- Category: Compliance
- Endpoint: enableComplianceEntity
- Method: POST
- Path: /api/json/ncmcompliance/enableDisableComplianceEntity
- Anchor: enableapolicyorrulegrouporrule
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#enableapolicyorrulegrouporrule

## Description

Allows to enable a policy or rule group or rule which have been already disabled.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/enableDisableComplianceEntity?apiKey=********&SELECTED_ITEM=RULE_GROUP&SELECTED_ITEM_ID=[201]&IS_ENABLE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| SELECTED_ITEM | - | yes | Indicates the item which is to be enabled or disabled |
| SELECTED_ITEM_ID | JSONArray | yes | Unique identifier of the selected items |
| IS_ENABLE | boolean | yes | Boolean value indicating if the selected items are to be enabled or disabled |

## Sample response (HTTP 200)

```json
{
  "ENABLE": {
    "statusMsg": "Rule enabled successfully",
    "isSuccess": true
  }}
```
