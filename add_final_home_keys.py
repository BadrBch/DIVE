
import pandas as pd
from openpyxl import load_workbook

def add_final_home_keys():
    file_path = 'DIVE25_Database.xlsx'
    wb = load_workbook(file_path)
    
    if 'HOME' in wb.sheetnames:
        ws = wb['HOME']
    else:
        print("Error: 'HOME' sheet not found.")
        return

    # New keys for Pillars and Footer
    new_data = {
        # Association Pillars (3 items)
        'home_assoc_pillar_1_title': 'INCLUSIVE COMMUNITY',
        'home_assoc_pillar_1_text': 'Open to newcomers and experts alike, encouraging peer learning and mentoring.',
        'home_assoc_pillar_2_title': 'PROJECT INCUBATION',
        'home_assoc_pillar_2_text': 'Support for exploratory and applied projects that highlight immersive storytelling.',
        'home_assoc_pillar_3_title': 'FACULTY MENTOR',
        'home_assoc_pillar_3_text': 'Ahmed Azough (ESILV)',
        
        # Research Pillars (3 items)
        'home_research_pillar_1_title': 'IMMERSIVE TECHNOLOGIES',
        'home_research_pillar_1_text': 'Interaction design, ergonomics, feedback loops in XR | AR, VR, MR experiences | AI and metaverse technologies | Security, privacy, ethics | Immersive tools for health, education, training',
        'home_research_pillar_2_title': 'COMPUTER VISION',
        'home_research_pillar_2_text': 'Object recognition, classification, segmentation | Facial analysis and affect detection | Gesture understanding, pose estimation | Deep learning and generative AI | 3D scene understanding | Robotic vision, SLAM',
        'home_research_pillar_3_title': 'DIGITAL TWINS',
        'home_research_pillar_3_text': 'Lifecycle management and interoperability | High-fidelity modelling and simulation | Data integration and real-time telemetry | Analytics dashboards | Use cases in smart cities and industry',
        
        # Footer
        'footer_title': 'Devinci Immersive Lab', # Re-confirming checking if different from hero
        'footer_copyright': 'Copyright © 2026 by Nicolas Travers'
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
            print(f"Added: {key}")
            next_row += 1
        else:
            print(f"Skipped (exists): {key}")

    wb.save(file_path)
    print("Excel updated successfully with final home keys.")

if __name__ == "__main__":
    add_final_home_keys()
