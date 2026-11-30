# List Device Group Details — NCM REST API

- Category: Device
- Endpoint: listDeviceGroupDetails
- Method: GET
- Path: /api/json/ncmdevice/listDeviceGroupDetails
- Anchor: listdevicegroupdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listdevicegroupdetails

## Description

This API retrieves supplementary information for a specified Device Group, including color codes for status visualization in the GUI. The response includes Device Group ID, Name, Description, backup status (Success, Failure, Not Backed Up), startup-running conflict status (InSync, Conflict, NotAvailable), compliance status (Compliant, Violation, NotAvailable), visibility as a public group, default group status, and the total number of devices in the group.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/listDeviceGroupDetails?apiKey=********&dGroupId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| dGroupId | long | yes | ID of the device group - This value can be obtained from the response of getDeviceGroupsList API. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
 "dGroup": {
 "backupData": {
 "data": [
 [
 "Success",
 1,
 "backupStatus",
 "success"
 ],
 [
 "Failure",
 4,
 "backupStatus",
 "failure"
 ],
 [
 "Not Backed Up",
 10,
 "backupStatus",
 "not_backed_up"
 ]
 ]
 },
 "startupConflict": {
 "data": [
 [
 "In Sync",
 4,
 "startupStatus",
 "insync"
 ],
 [
 "Conflict",
 1,
 "startupStatus",
 "conflict"
 ],
 [
 "Not Available",
 10,
 "startupStatus",
 "NA"
 ]
 ]
 },
 "deviceCount": 15,
 "baselineConflict": {
 "data": [
 [
 "In Sync",
 0,
 "baselineStatus",
 "insync"
 ],
 [
 "Conflict",
 5,
 "baselineStatus",
 "conflict"
... (102 lines total)
```
