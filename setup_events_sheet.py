
import pandas as pd
from openpyxl import load_workbook

def setup_events_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet logic
    if 'EVENTS' in wb.sheetnames:
        ws = wb['EVENTS']
        print("'EVENTS' sheet already exists")
    elif '5_Evenement' in wb.sheetnames:
        ws = wb['5_Evenement']
        ws.title = 'EVENTS'
        print("Renamed '5_Evenement' to 'EVENTS'")
    else:
        ws = wb.create_sheet('EVENTS')
        print("Created 'EVENTS' sheet")

    # Clear existing content
    ws.delete_rows(1, ws.max_row)

    # Define content structure
    data = [
        ['events_page_title', 'EVENTS'],
        ['events_main_title', 'IMMERSIVE SPACE @ DE VINCI FESTIVAL'],
        ['events_tagline', 'Showcase your XR projects'],
        ['events_date_label', 'April 3, 2025'],
        ['events_location', 'De Vinci Festival — Immersive Space, Paris-La Défense'],
        ['events_summary', 'Join us for the inaugural Immersive Space showcase.'],
        
        ['SECTION: HIGHLIGHTS', ''],
        ['HIGHLIGHTS_START', 'Item'],
        ['Live demos and hands-on experiences in VR, AR, XR, 360° media, haptics, and mixed reality.', ''],
        ['17 UX projects, 3 PR, 1 AS, 4 Virtual Vinci, and cross-school showcases.', ''],
        ['Expert feedback sessions with academic and industry partners.', ''],
        ['HIGHLIGHTS_END', ''],

        ['SECTION: TIMELINE', ''],
        ['TIMELINE_START', 'Milestone'],
        ['Intent to participate', ''],
        ['Registration form submission', ''],
        ['Immersive Space setup', ''],
        ['TIMELINE_END', ''],

        ['SECTION: WHY ATTEND', ''],
        ['WHY_ATTEND_START', 'Reason'],
        ['Network with industry pros', ''],
        ['Discover student innovation', ''],
        ['Experience latest XR tech', ''],
        ['WHY_ATTEND_END', ''],

        ['SECTION: PARTICIPATION', ''],
        ['PARTICIPATION_START', 'Task | Link | Link Label'],
        ['Review guidelines', '', ''],
        ['Submit project', 'https://forms.gle/xyz', 'Registration Form'],
        ['Prepare setup', '', ''],
        ['PARTICIPATION_END', ''],

        ['SECTION: CONTACTS', ''],
        ['CONTACTS_START', 'Role | Name/Email'],
        ['General Inquiries', 'Ahmed.azough@devinci.fr'],
        ['Technical Support', 'lab@devinci.fr'],
        ['CONTACTS_END', ''],

        ['SECTION: CTA', ''],
        ['cta_title', 'FOLLOW OUR IMMERSIVE LAB JOURNEY'],
        ['cta_text', 'Stay updated with the latest immersive technology projects, workshops, and events from the De Vinci Immersive Lab.'],
        ['cta_btn_text', 'VISIT OUR YOUTUBE CHANNEL'],
        ['cta_link', 'https://www.youtube.com/@DeVinciImmersiveLab']
    ]
    
    # Write data
    for i, row in enumerate(data, 1):
        ws.cell(row=i, column=1, value=row[0])
        ws.cell(row=i, column=2, value=row[1])
        if len(row) > 2:
             for j, cell_val in enumerate(row[2:], 3):
                ws.cell(row=i, column=j, value=cell_val)

    wb.save(file_path)
    print("Excel updated successfully: 'EVENTS' sheet populated.")

if __name__ == "__main__":
    setup_events_sheet()
