# Update Tag Custom Columns — NCM REST API

- Category: Tags
- Endpoint: updateTagCustomColumnDetails
- Method: POST
- Path: /api/json/ncmtags/updateTagCustomColumnDetails
- Anchor: updatetagcustomcolumns
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#updatetagcustomcolumns

## Description

Updates the default custom column details of a tag

## Example URL

```
http://localhost:8060/api/json/ncmtags/updateTagCustomColumnDetails?apiKey=********&customColName1=Location&customColName2=Contact%20Person&customColName3=Address
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| customColName1 | - | No | Custom column value1 |
| customColName2 | - | No | Custom column value2 |
| customColName3 | - | No | Custom column value3 |

## Sample response (HTTP 200)

```json
{"statusMsg":"Custom column names are updated for tags successfully!","isSuccess":true}
```
