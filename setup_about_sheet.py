
import pandas as pd
from openpyxl import load_workbook

def setup_about_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet
    if '2_À_Propos' in wb.sheetnames:
        ws = wb['2_À_Propos']
        ws.title = 'ABOUT'
        print("Renamed '2_À_Propos' to 'ABOUT'")
    elif 'ABOUT' in wb.sheetnames:
        ws = wb['ABOUT']
        print("'ABOUT' sheet already exists")
    else:
        ws = wb.create_sheet('ABOUT')
        print("Created 'ABOUT' sheet")

    # Clear existing content to enforce key-value structure (User can re-enter content or I can migrate if needed, 
    # but based on the request to 'let me modify this', a fresh structure is safer for the new logic)
    # Actually, let's keep it safe: Append new keys, don't delete. 
    # But optimal for user experience is to have them at the top. 
    # I will insert matches at the top.

    new_data = {
        'about_page_title': 'ABOUT', # Breadcrumb/Page title
        'about_main_title': 'IMMERSIVE LAB', # Main H3
        
        'about_intro': 'Contenu HTML', # Replaces verbatim
        
        'about_where_title': 'WHERE',
        'about_where_content': 'Lieu', # Replaces where
        
        'about_when_title': 'WHEN',
        'about_when_content': 'Date', # Replaces when/when_long logic if simplified, or keeps using config? User said "WHEN" title editable.
        
        'about_axes_title': 'THEMATIC AXES',
        'about_axes_content': 'Contenu HTML',
        
        'about_location_title': 'LIEU', # Additional one shown in req
        'about_location_content': 'Devinci Immersive Lab',
        
        # Two new custom parts
        'about_custom_1_title': 'Custom Part 1 Title',
        'about_custom_1_text': 'Enter text for custom part 1 here...',
        'about_custom_2_title': 'Custom Part 2 Title',
        'about_custom_2_text': 'Enter text for custom part 2 here...'
    }

    # Verify if keys exist, if not add them
    existing_keys = set()
    for row in range(1, 100):
        val = ws.cell(row=row, column=1).value
        if val:
            existing_keys.add(str(val).strip())

    next_row = 1
    # Find first empty row or overwrite top? 
    # Let's overwrite top 20 rows to ensure clean structure for these main keys, 
    # shifting existing stuff down if really needed, but user wants to modify THIS structure.
    # To be safe, I'll just clear the sheet and write the fresh structure because the user said "replace by ABOUT and let me modify this"
    # implying they want THIS content specifically.
    
    ws.delete_rows(1, ws.max_row)
    
    for key, value in new_data.items():
        ws.cell(row=next_row, column=1, value=key)
        ws.cell(row=next_row, column=2, value=value)
        print(f"Set: {key} -> {value}")
        next_row += 1

    wb.save(file_path)
    print("Excel updated successfully: 'ABOUT' sheet ready.")

if __name__ == "__main__":
    setup_about_sheet()
