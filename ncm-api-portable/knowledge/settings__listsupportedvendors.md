# List Supported Vendors — NCM REST API

- Category: Settings
- Endpoint: vendorList
- Method: GET
- Path: /api/json/ncmsettings/vendorList
- Anchor: listsupportedvendors
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listsupportedvendors

## Description

List All Vendors Supported by NCM

## Example URL

```
http://localhost:8060/api/json/ncmsettings/vendorList?apiKey= ********&IS_PRERENDER=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IS_PRERENDER | boolean | No | If set as 'true', deviceType of first vendor on list and custom column names will be provided If set as 'false' or not provided , only vendor list will be fetched |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
 "COLUMN_NAME2": "Custom Column 2",
 "COLUMN_NAME3": "Custom Column 3",
 "deviceTypes": [
 "3Com 4200G Series Switch",
 "3Com 4500 Series Switch",
 "3Com 5500 Series Switch",
 "3Com Menu Based Switches"
 ],
 "COLUMN_NAME1": "Custom Column 1",
 "Vendor": [
 {
 "DisplayName": "HPE (3Com)",
 "Name": "3Com"
 },
 {
 "DisplayName": "A10Networks",
 "Name": "A10Networks"
 },
 {
 "DisplayName": "Acme Packet",
 "Name": "AcmePacket"
 },
 {
 "DisplayName": "Adtran",
 "Name": "Adtran"
 },
 {
 "DisplayName": "ADVA",
 "Name": "ADVA"
 },
 {
 "DisplayName": "Alaxala",
 "Name": "Alaxala"
 },
 {
 "DisplayName": "Alcatel",
 "Name": "Alcatel"
 },
 {
 "DisplayName": "Allied Telesis",
 "Name": "AlliedTelesis"
 },
 {
 "DisplayName": "Anritsu",
 "Name": "Anritsu"
 },
 {
 "DisplayName": "Antaira",
 "Name": "Antaira"
 },
 {
 "DisplayName": "NetScout (Arbornetworks)",
 "Name": "Arbornetworks"
 },
 {
 "DisplayName": "Arista",
 "Name": "Arista"
 },
 {
... (493 lines total)
```
