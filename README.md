# How to Update Website Content

All website content is managed through **one Excel file**: `DIVE25_Database.xlsx`

---

## Quick Start: 3 Simple Steps

```
1. Edit Excel  →  2. Run Sync Script  →  3. Refresh Browser
```

---

## Edit the Excel File

Open the Excel file:
```bash
open DIVE25_Database.xlsx
```

### Excel Sheets → Website Pages

| Excel Sheet | Updates Page |
|-------------|-------------|
| **HOME** | Homepage (`index.php`) |
| **ABOUT** | About page (`about.php`) |
| **EDUCATION** | Education page (`education.php`) |
| **RESEARCH** | Research page (`research.php`) |
| **PROJECTS** | Projects page (`projects.php`) |
| **EVENTS** | Events page (`events.php`) |
| **CONTACT** | Contact page (`contact.php`) |

### How to Edit Content

1. Open `DIVE25_Database.xlsx`
2. Go to the sheet matching the page you want to edit
3. Find the row with the content you want to change
4. Edit the cells in **Value** column
5. Save the file (`Cmd+S`)

---

## Sync Changes to Website

After editing the Excel, run the sync script:

```bash
python3 sync_all_content.py
```

Or with virtual environment:
```bash
source .venv/bin/activate
python3 sync_all_content.py
```

The script will:
- Read all data from Excel
- Update `data/content.php`
- Display a sync report

---

## View Your Changes

Refresh your browser to see the updates:
- Press `Cmd+R` (Mac) or `F5` (Windows)
- Hard refresh: `Cmd+Shift+R` to clear cache

---

## Common Content Updates

### Change Page Title or Description

1. Open Excel → Go to the relevant sheet (HOME, ABOUT, etc.)
2. Find the row with `Key` = `title` or `description`
3. Edit the `Value` column
4. Save & sync

### Update Contact Information

1. Open Excel → **CONTACT** sheet
2. Edit email, phone, or address values
3. Save & sync

### Modify Team Members

1. Open Excel → **CONTACT** sheet
2. Find team member rows
3. Edit name, title, image path, or description
4. Save & sync

### Update YouTube Videos (Projects)

1. Open Excel → **PROJECTS** sheet
2. Find video rows
3. Edit `youtube_id` or `youtube_url` values
4. Save & sync

### Change Event Details

1. Open Excel → **EVENTS** sheet
2. Edit event titles, dates, descriptions, or highlights
3. Save & sync

---

## File Structure

| File | Purpose |
|------|---------|
| `DIVE25_Database.xlsx` | **Main content database** (edit this!) |
| `sync_all_content.py` | Sync script |
| `data/content.php` | Generated content (don't edit directly) |

---

## Important Rules

### DO
- Always edit content in the Excel file
- Save Excel before running sync
- Refresh browser after syncing

### DON'T
- Edit `data/content.php` directly (gets overwritten)
- Delete Excel column headers
- Leave required fields empty

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Changes not showing | Run sync script, then hard refresh (`Cmd+Shift+R`) |
| Sync script error | Activate venv: `source .venv/bin/activate` |
| Python not found | Install Python 3 or check path |

---

## Support

**Contact**: Ahmed Azough  
**Email**: [Ahmed.azough@devinci.fr](mailto:Ahmed.azough@devinci.fr)
