# Server URL Extractor

Extract `/server/` paths from sitemap XML files and export to structured JSON format.

## Usage

```bash
python extract_xml_urls.py
```

## Input

- `sitemap_projects.xml` - XML sitemap file containing server URLs

## Output

- `server_hrefs_from_sitemap.json` - JSON file with metadata and extracted paths

### Output Format

```json
{
  "metadata": {
    "source_file": "sitemap_projects.xml",
    "extraction_date": "2025-12-16T10:30:45.123456",
    "total_entries": 150,
    "unique_servers": 75
  },
  "hrefs": [
    {"href": "/server/example-mcp/author"},
    {"href": "/server/another-server/contributor"}
  ]
}
```

## Features

- ✅ Extracts path-only URLs (no full URLs)
- ✅ Removes duplicates
- ✅ Generates extraction metadata
- ✅ Counts unique servers
- ✅ Provides detailed summary report
