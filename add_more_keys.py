
import pandas as pd
from openpyxl import load_workbook

def add_more_keys():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    if 'HOME' in wb.sheetnames:
        ws = wb['HOME']
    else:
        print("Error: 'HOME' sheet not found.")
        return

    # New keys for Association and Research headers
    new_data = {
        'home_association_title': 'Virtual Vinci student association',
        'home_association_tagline': 'Empowering students to explore immersive technologies',
        'home_association_summary': 'The association will give curious and passionate students a dedicated place to explore, practice, and showcase immersive technologies.',
        'home_research_title': 'Vision & Immersion research group',
        'home_research_intro': 'Research focus on computer vision and immersive technologies.',
        'home_research_contact': 'Ahmed.azough@devinci.fr'
    }

    # Find the next empty row
    next_row = ws.max_row + 1
    
    # Check existing keys
    existing_keys = set()
    for row in range(1, next_row):
        val = ws.cell(row=row, column=1).value
        if val:
            existing_keys.add(str(val).strip())

    print(f"Adding {len(new_data)} new keys...")
    
    for key, value in new_data.items():
        if key not in existing_keys:
            ws.cell(row=next_row, column=1, value=key)
            ws.cell(row=next_row, column=2, value=value)
            print(f"Added: {key} -> {value}")
            next_row += 1
        else:
            print(f"Skipped (exists): {key}")

    wb.save(file_path)
    print("Excel updated successfully with additional keys.")

if __name__ == "__main__":
    add_more_keys()
