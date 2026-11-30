# Device CLI Configlet Result — NCM REST API

- Category: Settings
- Endpoint: detailedResult
- Method: GET
- Path: /api/json/ncmsettings/detailedResult
- Anchor: devicecliconfigletresult
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicecliconfigletresult

## Description

Provides the execution results of a configlet on a specified device, including status, output, and any errors encountered during execution.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/detailedResult?apiKey=********&resourceId=305&executionId=6
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | Unique identifier of the device for which the configlet execution result needs to be retrieved. |
| executionId | long | yes | Unique identifier of the execution whose result needs to be retrieved. |

## Sample response (HTTP 200)

```json
{
  "Status": "SUCCESS",
  "pdfUrl": "&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=6&RESOURCE_ID=305",
  "ResourceName": "10.5.X.X",
  "TemplateName": "Show Version Script",
  "ExecutionMode": "Script Execution Mode",
  "InvokedOn": "Nov 4, 2025 11:47 AM",
  "COMMAND_RESPONSE": [
    {
      "DEVICE_RESPOSE": [""],
      "commandClassCode": "green_Code",
      "COMMAND": "terminal length 0",
      "responseClassCode": "grey_Code"
    },
    {
      "DEVICE_RESPOSE": ["CiscoRouter140#"],
      "commandClassCode": "green_Code",
      "COMMAND": "show version",
      "responseClassCode": "grey_Code"
    },
    {
      "DEVICE_RESPOSE": [
        "Cisco IOS Software, C2951 Software (C2951-UNIVERSALK9-M), Version 15.4(3)M5, RELEASE SOFTWARE (fc1)",
        "Technical Support: http://www.cisco.com/techsupport",
        "Copyright (c) 1986-2016 by Cisco Systems, Inc.",
        "Compiled Tue 09-Feb-16 05:48 by prod_rel_team",
        "ROM: System Bootstrap, Version 15.0(1r)M6, RELEASE SOFTWARE (fc1)",
        "CiscoRouter140 uptime is 2 weeks, 3 days, 20 hours, 16 minutes",
        "System returned to ROM by reload at 11:52:08 UTC Fri Oct 17 2025",
        "System image file is flash0:c2951-universalk9-mz.SPA.154-3.M5.bin",
        "Last reload type: Normal Reload",
        "Last reload reason: Reload Command",
        "This product contains cryptographic features and is subject to United",
        "States and local country laws governing import, export, transfer and",
        "use. Delivery of Cisco cryptographic products does not imply",
        "third-party authority to import, export, distribute or use encryption.",
        "Importers, exporters, distributors and users are responsible for",
        "compliance with U.S. and local country laws. By using this product you",
        "agree to comply with applicable laws and regulations. If you are unable",
        "to comply with U.S. and local laws, return this product immediately.",
        "A summary of U.S. laws governing Cisco cryptographic products may be found at:",
        "http://www.cisco.com/wwl/export/crypto/tool/stqrg.html",
        "If you require further assistance please contact us by sending email to",
        "export@cisco.com.",
        "Cisco CISCO2951/K9 (revision 1.1) with 487424K/36864K bytes of memory.",
        "Processor board ID FGL153210AY",
        "3 Gigabit Ethernet interfaces",
        "1 terminal line",
        "DRAM configuration is 72 bits wide with parity enabled.",
        "255K bytes of non-volatile configuration memory.",
        "250880K bytes of ATA System CompactFlash 0 (Read/Write)",
        "License Info:",
        "License UDI:",
        "-------------------------------------------------",
        "Device#t PIDtttSN",
        "-------------------------------------------------",
        "*1 t CISCO2951/K9 FGL153210AY",
        "Technology Package License Information for Module:'c2951'",
        "------------------------------------------------------------------------",
        "Technology Technology-package Technology-package",
... (77 lines total)
```
