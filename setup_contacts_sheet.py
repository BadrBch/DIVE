
import pandas as pd
from openpyxl import load_workbook

def setup_contacts_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet logic
    if 'CONTACTS' in wb.sheetnames:
        ws = wb['CONTACTS']
        print("'CONTACTS' sheet already exists")
    elif '10_Contacts' in wb.sheetnames:
        ws = wb['10_Contacts']
        ws.title = 'CONTACTS'
        print("Renamed '10_Contacts' to 'CONTACTS'")
    else:
        ws = wb.create_sheet('CONTACTS')
        print("Created 'CONTACTS' sheet")

    # Clear existing content
    ws.delete_rows(1, ws.max_row)

    # Define content structure
    data = [
        ['contact_page_title', 'CONTACT'],
        ['contact_address_long', '47 Boulevard de Pesaro, 92000 Nanterre, France'],
        ['contact_email_intro', 'For collaborations and information:'],
        ['contact_email', 'Ahmed.azough@devinci.fr'],
        
        ['SECTION: SOCIAL MEDIA (Leave empty to use global config)', ''],
        ['social_twitter', ''],
        ['social_facebook', ''],
        ['social_linkedin', ''],
        ['social_youtube', ''],

        ['SECTION: TEAM (Up to 10 people)', ''],
        ['TEAM_LIST_START', ''],
        ['First Name', 'Last Name', 'Job Title', 'Email', 'Image URL (e.g. images/team-1.jpg)'],
        ['Member 1', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 2', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 3', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 4', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 5', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 6', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 7', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 8', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 9', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['Member 10', 'Name', 'Job Title', 'email@devinci.fr', 'images/team-placeholder.jpg'],
        ['TEAM_LIST_END', '']
    ]
    
    # Write data
    for i, row in enumerate(data, 1):
        ws.cell(row=i, column=1, value=row[0])
        ws.cell(row=i, column=2, value=row[1])

    wb.save(file_path)
    print("Excel updated successfully: 'CONTACTS' sheet populated.")

if __name__ == "__main__":
    setup_contacts_sheet()
