
import pandas as pd
from openpyxl import load_workbook

def setup_research_sheet():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    # Rename sheet
    if '4_Recherche' in wb.sheetnames:
        ws = wb['4_Recherche']
        ws.title = 'RESEARCH'
        print("Renamed '4_Recherche' to 'RESEARCH'")
    elif 'RESEARCH' in wb.sheetnames:
        ws = wb['RESEARCH']
        print("'RESEARCH' sheet already exists")
    else:
        ws = wb.create_sheet('RESEARCH')
        print("Created 'RESEARCH' sheet")

    # Clear existing content
    ws.delete_rows(1, ws.max_row)

    # Define content structure
    data = [
        ['research_page_title', 'RESEARCH'],
        ['research_main_title', 'VISION & IMMERSION RESEARCH GROUP'],
        ['research_intro', 'Research focus on computer vision and immersive technologies.'],
        ['research_contact', 'Ahmed.azough@devinci.fr'],
        
        ['SECTION: PILLARS', ''],
        ['pillars_title', 'PILIERS DE RECHERCHE'],
        ['RESEARCH_PILLARS_START', 'Domain | Subjects'],
        ['IMMERSIVE TECHNOLOGIES', 'Interaction design, ergonomics, feedback loops in XR | AR, VR, MR experiences | AI and metaverse technologies | Security, privacy, ethics | Immersive tools for health, education, training'],
        ['COMPUTER VISION', 'Object recognition, classification, segmentation | Facial analysis and affect detection | Gesture understanding, pose estimation | Deep learning and generative AI | 3D scene understanding | Robotic vision, SLAM'],
        ['DIGITAL TWINS', 'Lifecycle management and interoperability | High-fidelity modelling and simulation | Data integration and real-time telemetry | Analytics dashboards | Use cases in smart cities and industry'],
        ['RESEARCH_PILLARS_END', ''],

        ['SECTION: PARTNERS', ''],
        ['partners_title', 'XR ECOSYSTEM & PARTNERS'],
        ['partners_intro', 'A curated shortlist of vendors and studios aligned with Virtual Vinci and the Vision & Immersion research focus.'],
        ['PARTNERS_LIST_START', 'Name | Offering | Themes | Technology | Advantages | Limits | Client URL'],
        ['I-OASIS', 'XR catalogue for professional training', 'Technology, robotics, ecological transition', 'VR and AR training content on demand', 'Turnkey learning experiences', 'Pricing details pending', 'https://i-oasis.fr'],
        ['ANTILOGY', 'XR training and advisory services', 'Inclusive leadership, neurodiversity', 'VR facilitated workshops', 'Strong experiential learning design', 'Catalog overview required', 'https://www.antilogy.fr/'],
        ['REALITY ACADEMY', 'Corporate XR academy', 'Management, inclusivity, safety', 'Library of VR modules', 'Ready-to-use library for quick deployments', 'Needs curriculum alignment', 'https://realityacademy.fr/'],
        ['PITCHBOY', 'Conversational simulation platform', 'Soft skills, customer success', 'XR and AI-driven dialogue scenarios', 'Real-time feedback on interpersonal skills', 'Requires content customisation', 'https://pitchboy.com/'],
        ['SERIOUS FACTORY', 'Authoring tools and custom simulations', 'Serious games, soft skills, onboarding', 'Virtual Training Suite and 3D scenarios', 'High customisation capabilities', 'Production effort per scenario', 'https://www.seriousfactory.com/'],
        ['6FREEDOM', 'XR design studio', 'Industry, healthcare, luxury projects', 'Advanced XR design and development', 'Hands-on design support from experts', 'Project-based, budget per brief', 'https://6freedom.studio/'],
        ['PARTNERS_LIST_END', ''],

        ['SECTION: RESOURCES', ''],
        ['resources_title', 'RESEARCH RESOURCES'],
        ['resources_intro', 'Research briefs, calls for papers, and industry reports.'],
        ['RESEARCH_RESOURCES_START', 'Label | Description | Path'],
        ['DEVINCI HIGHER EDUCATION TEST', 'Devinci Immersive Lab', 'downloads/vision-immersion.pdf'],
        ['RESEARCH_RESOURCES_END', '']
    ]
    
    # Write data
    for i, row in enumerate(data, 1):
        ws.cell(row=i, column=1, value=row[0])
        ws.cell(row=i, column=2, value=row[1])
        if len(row) > 2:
             for j, cell_val in enumerate(row[2:], 3):
                ws.cell(row=i, column=j, value=cell_val)

    wb.save(file_path)
    print("Excel updated successfully: 'RESEARCH' sheet populated.")

if __name__ == "__main__":
    setup_research_sheet()
