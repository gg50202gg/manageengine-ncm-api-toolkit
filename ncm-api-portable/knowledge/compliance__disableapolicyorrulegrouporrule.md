# Disable a Policy or Rule Group or Rule — NCM REST API

- Category: Compliance
- Endpoint: disableComplianceEntity
- Method: POST
- Path: /api/json/ncmcompliance/enableDisableComplianceEntity
- Anchor: disableapolicyorrulegrouporrule
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#disableapolicyorrulegrouporrule

## Description

Allows to disable a policy or rule group or rule. Disabling a rule will disable it from all the rule groups and policies where it has been associated

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/enableDisableComplianceEntity?apiKey=********&SELECTED_ITEM=RULE&SELECTED_ITEM_ID=[901]&IS_ENABLE=false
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
{"DISABLE": {
    "statusMsg": "Rule disabled successfully",
    "isSuccess": true
  }
}
```
