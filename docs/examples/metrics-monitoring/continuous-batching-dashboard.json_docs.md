# Documentation for `examples/metrics-monitoring/continuous-batching-dashboard.json`

## File Metadata

- **Full Path**: `examples/metrics-monitoring/continuous-batching-dashboard.json`
- **File Size**: 33,502 bytes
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
                "target": {
                    "limit": 100,
                    "matchAny": false,
                    "tags": [],
                    "type": "dashboard"
                },
                "type": "dashboard"
            }
        ]
    },
    "editable": true,
    "fiscalYearStartMonth": 0,
    "graphTooltip": 0,
    "id": 2,
    "links": [],
    "panels": [
        {
            "datasource": {
                "type": "prometheus",
                "uid": "PBFA97CFB590B2093"
            },
            "description": "Memory usage of the PagedAttentionCache",
            "fieldConfig": {
                "defaults": {
                    "color": {
                        "mode": "thresholds"
                    },
                    "mappings": [],
                    "max": 10737418240,
                    "min": 0,
                    "thresholds": {
                        "mode": "absolute",
                        "steps": [
                            {
                                "color": "green"
                            },
                            {
                                "color": "yellow",
                                "value": 5368709120
                            },
                            {
                                "color": "red",
                                "value": 8589934592
                            }
                        ]
                    },
                    "unit": "bytes"
                },
                "overrides": []
            },
            "gridPos": {
                "h": 8,
                "w": 6,
                "x": 0,
                "y": 0
            },
            "id": 2,
            "options": {
                "minVizHeight": 75,
                "minVizWidth": 75,
                "orientation": "auto",
                "reduceOptions": {
                    "calcs": [
                        "lastNotNull"
                    ],
                    "fields": "",
                    "values": false
                },
                "showThresholdLabels": false,
                "showThresholdMarkers": true,
                "sizing": "auto"
            },
            "pluginVersion": "12.0.0",
            "targets": [
                {
                    "datasource": {
                        "type": "prometheus",
                        "uid": "PBFA97CFB590B2093"
                    },
                    "disableTextWrap": false,
                    "editorMode": "builder",
                    "expr": "kv_cache_memory_bytes",
                    "fullMetaSearch": false,
                    "includeNullMetadata": true,
                    "legendFormat": "__auto",
                    "range": true,
                    "refId": "A",
                    "useBackend": false
                }
            ],
            "title": "KV Cache Memory Usage",
            "transparent": true,
            "type": "gauge"
        },
        {
            "datasource": {
                "type": "prometheus",
                "uid": "PBFA97CFB590B2093"
            },
            "fieldConfig": {
                "defaults": {
                    "color": {
                        "mode": "thresholds"
                    },
                    "mappings": [],
                    "thresholds": {
                        "mode": "absolute",
                        "steps": [
                            {
                                "color": "dark-blue"
                            }
                        ]
                    }
                },
                "overrides": []
            },
            "gridPos": {
                "h": 8,
                "w": 6,
                "x": 6,
                "y": 0
            },
            "id": 13,
            "options": {
                "colorMode": "value",
                "graphMode": "area",
                "justifyMode": "auto",
                "orientation": "auto",
                "percentChangeColorMode": "standard",
                "reduceOptions": {
                    "calcs": [
                        "lastNotNull"
                    ],
                    "fields": "",
                    "values": false
                },
                "showPercentChange": false,
                "textMode": "auto",
                "wideLayout": true
            },
            "pluginVersion": "12.0.0",
            "targets": [
                {
                    "disableTextWrap": false,
                    "editorMode": "builder",
                    "expr": "active_requests_count",
                    "fullMetaSearch": false,
                    "includeNullMetadata": true,
                    "legendFormat": "__auto",
                    "range": true,
                    "refId": "A",
                    "useBackend": false
                }
            ],
            "title": "Active Requests",
            "transparent": true,
            "type": "stat"
        },
        {
            "datasource": {
                "type": "prometheus",
                "uid": "PBFA97CFB590B2093"
            },
            "fieldConfig": {
                "defaults": {
                    "color": {
                        "mode": "thresholds"
                    },
                    "mappings": [],
                    "thresholds": {
                        "mode": "absolute",
                        "steps": [
                            {
                                "color": "dark-orange"
                            }
                        ]
                    }
                },
                "overrides": []
            },
            "gridPos": {
                "h": 8,
                "w": 6,
                "x": 12,
                "y": 0
            },
            "id": 14,
```

*Note: Showing first 200 lines of 974 total lines. See original file for complete content.*

## High-Level Overview

This file `continuous-batching-dashboard.json` is located at `examples/metrics-monitoring` in the Hugging Face Transformers repository.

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
- `panels`
- `preload`
- `refresh`
- `schemaVersion`
- `tags`
- `templating`
- `time`
- `timepicker`
- `timezone`
- `title`
- `uid`
- `version`
## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `examples/metrics-monitoring/`

This location suggests it contains example code demonstrating library usage.

## Performance & Complexity

- **Lines of Code**: 974
- **File Size**: 33,502 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `examples/metrics-monitoring/index.md` for an index of related files in this folder
- See `examples/metrics-monitoring/doc.md` for folder-level documentation
- See `examples/metrics-monitoring/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`continuous-batching-dashboard.json_kw.md`](./continuous-batching-dashboard.json_kw.md)
- **Original source**: `../../examples/metrics-monitoring/continuous-batching-dashboard.json`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
