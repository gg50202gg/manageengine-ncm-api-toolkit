# Get Change management Profile Details — NCM REST API

- Category: Change Management
- Endpoint: getNotificationRuleDetails
- Method: GET
- Path: /api/json/ncmchange/getNotificationRuleDetails
- Anchor: getchangemanagementprofiledetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#getchangemanagementprofiledetails

## Description

Retrieves the details of the specified Change Management profile, including its configuration, event types, associated device details, and associated templates.

## Example URL

```
http://localhost:8060/api/json/ncmchange/getNotificationRuleDetails?apiKey=********&ruleId=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ruleId | long | yes | Specifies the ID of the Change Management Profile to retrieve its details. |

## Sample response (HTTP 200)

```json
{
    "createdByName": "system",
    "preRender": {
        "typeVariables": {
            "BACKUP": {
                "Invoked By": "$backup_invokedby"
            },
            "FIRMWARE_VULNERABILITY": {
                "Published Date": "$fwv_published",
                "Vulnerability Type": "$fwv_vulnerability_type",
                "Base Score": "$fwv_basescore",
                "CVE ID": "$fwv_cveid",
                "Summary": "$fwv_summary",
                "Reference URL": "$fwv_reference_urls",
                "Severity": "$fwv_severity",
                "Last Updated Date": "$fwv_last_updated"
            },
            "STARTUP_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "BASELINE_CONFLICT": {
                "Changed By": "$config_changed_by",
                "Change Type": "$config_change_type",
                "Annotation": "$config_annotation"
            },
            "EOL_EOS": {
                "Managed Status": "$managed",
                "SysLog Status": "$syslog_status",
                "Startup Conflict": "$startup_conflict",
                "Message": "$message",
                "System Location": "$system_location",
                "Profile": "$profile_name",
                "Template": "$template_name",
                "OS Type": "$os_type",
                "Serial Number": "$serial_number",
                "Credential Status": "$cred_validity",
                "OS Version": "$os_version",
                "IP Address": "$ipaddress",
                "End Of Support Date": "$end_of_support",
                "End Of Sale Date": "$end_of_sale",
                "System Contact": "$system_contact",
                "Last Operation Status": "$last_operation_status",
                "Device Template": "$device_template",
                "Compliance Status": "$compliance_status",
                "Custom Column 2": "$custom_column2",
                "Custom Column 1": "$custom_column1",
                "Device Type": "$device_type",
                "Custom Column 3": "$custom_column3",
                "Vendor": "$system_vendor",
                "Host Name": "$host_name",
                "System Description": "$system_desc",
                "MAC Address": "$mac_address",
                "Backup Status": "$backup_status",
                "Series": "$series",
                "Last Backup At": "$last_backup",
                "Baseline Running Conflict": "$baseline_conflict",
                "Model": "$model",
                "Profile Trigger Time": "$ruleTriggerTime"
... (207 lines total)
```
