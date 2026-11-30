# Delete Credential Rule Audit — NCM REST API

- Category: Tags
- Endpoint: deleteCrRuleAudit
- Method: POST
- Path: /api/json/ncmtags/deleteCrRuleAudit
- Anchor: deletecredentialruleaudit
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#deletecredentialruleaudit

## Description

This API is used to delete the specified credential rule audit records.

## Example URL

```
http://localhost:8060/api/json/ncmtags/deleteCrRuleAudit?apiKey=********&AUDIT_IDS=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| AUDIT_IDS | JSONArray | yes | Array of unique identifiers of the credential rule audit records that are being deleted. You can use the getCrRuleAudit API to obtain the AUDIT ID. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Audit record(s) removed successfully.","isSuccess":true}
```
