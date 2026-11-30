# Edit SCP Server Settings — NCM REST API

- Category: Settings
- Endpoint: updateSCPDetails
- Method: POST
- Path: /api/json/ncmsettings/updateSCPDetails
- Anchor: editscpserversettings
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editscpserversettings

## Description

Updates SCP configuration details like credentials, bind IP and service state

## Example URL

```
http://localhost:8060/api/json/ncmsettings/updateSCPDetails?apiKey=********&scp_username=deviceexpert&scp_currentPwd=oldpass123&scp_password=newsecurepass&SCP_BINDTO_IP=allip&SCP_SERVER_IP=10.5.x.x&SCP_START_SERVICE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| scp_username | - | No | Username used for SCP authentication. |
| scp_currentPwd | String | No | Current password to validate before updating. |
| scp_password | String | No | New password to set for SCP access. |
| SCP_BINDTO_IP | - | No | IP address to which SCP service binds. |
| SCP_SERVER_IP | - | No | SCP server IP for connectivity. |
| SCP_START_SERVICE | boolean | No | Indicates whether to start or stop the scp service |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Updated Successfully",
  "isSuccess": true
}
```
