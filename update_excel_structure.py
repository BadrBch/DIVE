
import pandas as pd
from openpyxl import load_workbook

def update_excel_structure():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # 1. Rename '1_Configuration' to 'HOME'
    if '1_Configuration' in wb.sheetnames:
        print("Renaming '1_Configuration' to 'HOME'...")
        ws = wb['1_Configuration']
        ws.title = 'HOME'
    elif 'HOME' in wb.sheetnames:
         print("'HOME' sheet already exists, using it.")
         ws = wb['HOME']
    else:
        print("Error: Could not find '1_Configuration' or 'HOME' sheet.")
        return

    # 2. Add new keys and values
    # Existing keys map (to avoid duplicates or finding where to append)
    # We'll just append to the end for simplicity, or check if they exist
    
    new_data = {
        'menu_home': 'HOME',
        'menu_about': 'ABOUT',
        'menu_education': 'EDUCATION',
        'menu_research': 'RESEARCH',
        'menu_projects': 'PROJECTS',
        'menu_events': 'EVENTS',
        'menu_contact': 'CONTACT',
        'hero_title': 'Devinci Immersive LAB',
        'home_registration_title': 'REGISTRATION',
        'home_registration_text': 'Secure your place in the Immersive Space showcase at the De Vinci Festival.',
        'home_registration_btn': 'ACCESS REGISTRATION DETAILS'
    }

    # Find the next empty row
    next_row = ws.max_row + 1
    
    # Check existing keys to avoid duplicates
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
    print("Excel updated successfully.")

if __name__ == "__main__":
    update_excel_structure()
