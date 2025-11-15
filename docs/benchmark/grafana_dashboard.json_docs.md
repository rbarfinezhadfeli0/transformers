# Documentation for `benchmark/grafana_dashboard.json`

## File Metadata

- **Full Path**: `benchmark/grafana_dashboard.json`
- **File Size**: 65,620 bytes
- **File Type**: .json
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```json
{
  "annotations": {
    "list": [
      {
        "builtIn": 1,
        "datasource": {
          "type": "grafana",
          "uid": "-- Grafana --"
        },
        "enable": true,
        "hide": true,
        "iconColor": "rgba(0, 211, 255, 1)",
        "name": "Annotations & Alerts",
        "type": "dashboard"
      }
    ]
  },
  "editable": true,
  "fiscalYearStartMonth": 0,
  "graphTooltip": 0,
  "id": 1,
  "links": [
    {
      "asDropdown": false,
      "icon": "external link",
      "includeVars": false,
      "keepTime": false,
      "tags": [],
      "targetBlank": false,
      "title": "Go to data",
      "tooltip": "Go to data",
      "type": "link",
      "url": "http://transformers-benchmarks.hf.co/d/fdz33iyzln9c0a/transformers-benchmarks?orgId=1&from=${StartTime}&to=${EndTime}"
    }
  ],
  "liveNow": true,
  "panels": [
    {
      "datasource": {
        "default": true,
        "type": "grafana-postgresql-datasource",
        "uid": "be28nkzirtb0gd"
      },
      "fieldConfig": {
        "defaults": {
          "color": {
            "mode": "thresholds"
          },
          "custom": {
            "align": "left",
            "cellOptions": {
              "type": "auto"
            },
            "inspect": false
          },
          "mappings": [],
          "thresholds": {
            "mode": "absolute",
            "steps": [
              {
                "color": "green",
                "value": null
              },
              {
                "color": "red",
                "value": 80
              }
            ]
          }
        },
        "overrides": [
          {
            "matcher": {
              "id": "byName",
              "options": "gpu_name"
            },
            "properties": [
              {
                "id": "custom.width",
                "value": 202
              }
            ]
          },
          {
            "matcher": {
              "id": "byName",
              "options": "left"
            },
            "properties": [
              {
                "id": "custom.width",
                "value": 407
              }
            ]
          },
          {
            "matcher": {
              "id": "byName",
              "options": "commit_message"
            },
            "properties": [
              {
                "id": "custom.width",
                "value": 524
              }
            ]
          },
          {
            "matcher": {
              "id": "byName",
              "options": "commit_id"
            },
            "properties": [
              {
                "id": "custom.width",
                "value": 353
              }
            ]
          },
          {
            "matcher": {
              "id": "byName",
              "options": "model_id"
            },
            "properties": [
              {
                "id": "custom.width",
                "value": 216
              }
            ]
          }
        ]
      },
      "gridPos": {
        "h": 6,
        "w": 24,
        "x": 0,
        "y": 0
      },
      "id": 5,
      "options": {
        "cellHeight": "sm",
        "footer": {
          "countRows": false,
          "fields": "",
          "reducer": [
            "sum"
          ],
          "show": false
        },
        "showHeader": true,
        "sortBy": []
      },
      "pluginVersion": "11.2.2",
      "targets": [
        {
          "datasource": {
            "default": true,
            "type": "grafana-postgresql-datasource",
            "uid": "be28nkzirtb0gd"
          },
          "editorMode": "code",
          "format": "table",
          "rawQuery": true,
          "rawSql": "SELECT commit_id, commit_message, metadata->>'gpu_name' as gpu_name, metadata->>'model_id' as model_id, created_at AS date FROM benchmarks WHERE branch = '${branch}' AND metadata->>'gpu_name' = '${gpu_name}' ORDER BY benchmark_id DESC LIMIT ${last_n_commits};",
          "refId": "A",
          "sql": {
            "columns": [
              {
                "parameters": [
                  {
                    "name": "commit_id",
                    "type": "functionParameter"
                  }
                ],
                "type": "function"
              },
              {
                "parameters": [
                  {
                    "name": "gpu_name",
                    "type": "functionParameter"
                  }
                ],
                "type": "function"
              }
            ],
            "groupBy": [
              {
                "property": {
                  "type": "string"
                },
                "type": "groupBy"
              }
            ],
            "limit": 50,
            "whereJsonTree": {
              "children1": [
                {
                  "id": "baaa8aaa-89ab-4cde-b012-31922f96de3f",
```

*Note: Showing first 200 lines of 2376 total lines. See original file for complete content.*

## High-Level Overview

This file `grafana_dashboard.json` is located at `benchmark` in the Hugging Face Transformers repository.

**File Type**: Configuration file

This file contains configuration data in a structured format, used to configure various aspects of the project.

## Detailed Walkthrough

### JSON Structure

This JSON file contains 18 top-level element(s).

**Top-level keys**:

- `annotations`
- `editable`
- `fiscalYearStartMonth`
- `graphTooltip`
- `id`
- `links`
- `liveNow`
- `panels`
- `schemaVersion`
- `tags`
- `templating`
- `time`
- `timepicker`
- `timezone`
- `title`
- `uid`
- `version`
- `weekStart`
## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `benchmark/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 2,376
- **File Size**: 65,620 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `benchmark/index.md` for an index of related files in this folder
- See `benchmark/doc.md` for folder-level documentation
- See `benchmark/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`grafana_dashboard.json_kw.md`](./grafana_dashboard.json_kw.md)
- **Original source**: `../../benchmark/grafana_dashboard.json`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
