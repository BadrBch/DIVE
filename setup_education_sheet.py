
import pandas as pd
from openpyxl import load_workbook

def setup_education_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet
    if '3_Association_VirtualVinci' in wb.sheetnames:
        ws = wb['3_Association_VirtualVinci']
        ws.title = 'EDUCATION'
        print("Renamed '3_Association_VirtualVinci' to 'EDUCATION'")
    elif 'EDUCATION' in wb.sheetnames:
        ws = wb['EDUCATION']
        print("'EDUCATION' sheet already exists")
    else:
        ws = wb.create_sheet('EDUCATION')
        print("Created 'EDUCATION' sheet")

    # Clear existing content to enforce clean structure
    ws.delete_rows(1, ws.max_row)

    # Define content structure
    data = [
        ['education_page_title', 'EDUCATION'],
        ['education_main_title', 'VIRTUAL VINCI STUDENT ASSOCIATION'],
        ['education_description', 'The association will give curious and passionate students a dedicated place to explore, practice, and showcase immersive technologies.'],
        
        ['SECTION: PILLARS', ''],
        ['pillar_1_title', 'Inclusive community'],
        ['pillar_1_desc', 'Open to newcomers and experts alike, encouraging peer learning and mentoring.'],
        ['pillar_2_title', 'Project incubation'],
        ['pillar_2_desc', 'Support for exploratory and applied projects that highlight immersive storytelling.'],
        ['pillar_3_title', 'Faculty mentor'],
        ['pillar_3_desc', 'Ahmed Azough (ESILV)'],
        
        ['SECTION: FIRST YEAR', ''],
        ['first_year_title', 'FIRST-YEAR PRIORITIES'],
        ['action_1', 'Regular demonstrations during campus events and external challenges.'],
        ['action_2', 'Workshops and tutorials on Unity, Unreal, and Blender.'],
        
        ['SECTION: CONTACTS', ''],
        ['contact_1_label', 'President'],
        ['contact_1_value', 'John Doe'],
        ['contact_2_label', 'Email'],
        ['contact_2_value', 'association@devinci.fr'],

        ['SECTION: HARDWARE', ''],
        ['hardware_title', 'IMMERSIVE HARDWARE FOR STUDENTS'],
        ['hardware_intro', 'The Immersive Lab and partner schools currently operate 33 headsets and accessories available for student projects.'],
        ['HARDWARE_LIST_START', 'Equipment | Qty'],
        ['Meta Oculus Go', '5'],
        ['Meta Quest 3 (128 GB)', '10'],
        ['Meta Link Cable', '3'],
        ['Meta Quest 1', '10'],
        ['Meta Quest 2', '3'],
        ['HTC Vive', '1'],
        ['HARDWARE_LIST_END', ''],

        ['SECTION: UPGRADES', ''],
        ['upgrades_title', 'INVESTISSEMENTS PRIORITAIRES'],
        ['UPGRADE_LIST_START', 'Item | Priority | Qty | Unit Cost'],
        ['Apple Vision Pro', 'Medium'],
        ['Magic Leap 2 Dev Pro', 'High'],
        ['Intel RealSense Depth Camera D457', 'Medium'],
        
        ['SECTION: RESOURCES', ''],
        ['resources_title', 'EDUCATION RESOURCES'],
        ['resources_intro', 'Documents and planning for the student association and hardware.'],
        ['RESOURCES_LIST_START', 'Label | Description | Path'],
        ['ATTESTATION – PRIX DU MEILLEUR PROJET XR', 'Certificate template', 'docs/attestation.pdf'],
        ['BAROMETRE DES USAGES 2023', 'Usage insights', 'docs/barometre.pdf'],
        ['DEVIS EQUIPEMENTS ESILV', 'Cost breakdown for hardware', 'docs/devis.pdf'],
        ['INVENTAIRE CASQUES VR (XLSX)', 'VR headsets list', 'docs/inventaire.xlsx'],
        ['VIRTUAL VINCI - PROJECT CHARTER', 'Association charter', 'docs/charter.pdf'],
        ['VIRTUAL VINCI - YEAR-ONE PLANNING', 'Planning document', 'docs/planning.pdf'],
        ['RESOURCES_LIST_END', '']
    ]
    
    # Write data
    for i, row in enumerate(data, 1):
        ws.cell(row=i, column=1, value=row[0])
        ws.cell(row=i, column=2, value=row[1])
        if len(row) > 2:
            ws.cell(row=i, column=3, value=row[2])

    wb.save(file_path)
    print("Excel updated successfully: 'EDUCATION' sheet populated.")

if __name__ == "__main__":
    setup_education_sheet()
