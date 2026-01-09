
import pandas as pd
from openpyxl import load_workbook

def setup_projects_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet logic (Create new PROJECTS sheet)
    if '11_Projets_Videos' in wb.sheetnames:
        # We might want to keep the old one or just create a new one.
        # User said "pareillement pour 5_Evenement par PROJECTS"
        # I'll check if 5_Evenement exists and rename it or create new PROJECTS.
        # Safest is to create/use 'PROJECTS'.
        pass

    if 'PROJECTS' in wb.sheetnames:
        ws = wb['PROJECTS']
        print("'PROJECTS' sheet already exists")
    elif '11_Projets_Videos' in wb.sheetnames:
        # Use valid logic: If PROJECTS doesn't exist, try to rename 11
        ws = wb['11_Projets_Videos']
        ws.title = 'PROJECTS'
        print("Renamed '11_Projets_Videos' to 'PROJECTS'")
    else:
        ws = wb.create_sheet('PROJECTS')
        print("Created 'PROJECTS' sheet")

    # Clear existing content
    ws.delete_rows(1, ws.max_row)

    # Define content structure
    data = [
        ['projects_page_title', 'PROJECTS'],
        ['projects_main_title', 'XR PROJECTS SHOWCASE'],
        ['projects_intro', 'Discover the innovative immersive technology projects developed by our community at the Immersive Lab. From virtual reality experiences to augmented reality applications, our students and researchers push the boundaries of what\'s possible with XR.'],
        
        ['SECTION: VIDEOS', ''],
        ['PROJECTS_LIST_START', ''],
        ['Title', 'Category', 'Description', 'YouTube Link'],
        ['Project XR Demo 1', 'VR Experience', 'Video Test', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'],
        ['Project XR Demo 2', 'AR Application', 'Augmented reality application demonstrating computer vision and spatial computing technologies.', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'],
        ['Project XR Demo 3', 'Mixed Reality', 'Mixed reality project combining physical and virtual elements for enhanced user experiences.', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'],
        ['PROJECTS_LIST_END', ''],

        ['SECTION: SHOWCASE CTA', ''],
        ['showcase_title', 'SHOWCASE YOUR XR PROJECT'],
        ['showcase_text', 'Have you developed an innovative immersive technology project? We\'d love to feature it in our showcase! Share your work with the Virtual Vinci community and inspire others.'],
        ['submit_btn_text', 'SUBMIT YOUR PROJECT'],
        ['submit_link', 'mailto:Ahmed.azough@devinci.fr?subject=Project Submission - DIVE 2025'],
        ['channel_btn_text', 'Visit Our Channel'],
        ['channel_link', 'https://www.youtube.com/@DeVinciImmersiveLab'],

        ['SECTION: CATEGORIES', ''],
        ['categories_title', 'PROJECT CATEGORIES'],
        ['categories_intro', 'Our projects span across multiple domains of immersive technologies.'],
        ['CATEGORIES_LIST_START', 'Title | Description | Icon (optional)'],
        ['VIRTUAL REALITY', 'Immersive VR experiences for education, training, entertainment, and research applications.', 'puzzle'],
        ['AUGMENTED REALITY', 'AR applications enhancing real-world environments with digital overlays and interactive content.', 'bullseye'],
        ['MIXED REALITY', 'MR solutions combining physical and virtual elements for collaborative and interactive experiences.', 'earth-globe'],
        ['CATEGORIES_LIST_END', '']
    ]
    
    # Write data
    for i, row in enumerate(data, 1):
        ws.cell(row=i, column=1, value=row[0])
        ws.cell(row=i, column=2, value=row[1])
        if len(row) > 2:
             for j, cell_val in enumerate(row[2:], 3):
                ws.cell(row=i, column=j, value=cell_val)

    wb.save(file_path)
    print("Excel updated successfully: 'PROJECTS' sheet populated.")

if __name__ == "__main__":
    setup_projects_sheet()
