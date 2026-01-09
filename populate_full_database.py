
import openpyxl
from openpyxl import load_workbook

def populate_database():
    file_path = 'DIVE25_Database.xlsx'
    try:
        wb = load_workbook(file_path)
    except FileNotFoundError:
        print("Error: Database file not found. Run setup scripts first.")
        return

    # Helper to safe set cell
    def set_kv(ws, key, value):
        for row in ws.iter_rows():
            if row[0].value == key:
                row[1].value = value
                return
        # If not found, append? No, better to stick to structure.
        # But we can assume the setup scripts created the structure.

    # 1. ABOUT & MISSION -> ABOUT Sheet
    if 'ABOUT' in wb.sheetnames:
        ws = wb['ABOUT']
        set_kv(ws, 'about_page_title', 'ABOUT THE LAB')
        set_kv(ws, 'about_main_title', 'DE VINCI IMMERSIVE LAB')
        set_kv(ws, 'about_intro', 'The De Vinci Immersive Lab (often integrated within the Institute for Future Technologies - IFT) is the primary research and innovation hub for immersive technologies at the Pôle Léonard de Vinci in Paris-La Défense.')
        set_kv(ws, 'about_mission', 'To invent "Future Technologies" that are human-centered, exploring how Extended Reality (XR) and AI can reshape retail, communication, and security. We bridge ESILV (Engineering), EMLV (Management), and IIM (Multimedia), focusing on "Visual Engineering" and "Creative Technology".')
        # We don't have a History field explicitly, so I'll put Identity in Mission or create a new block if I could, but sticking to existing keys is safer for now.
        set_kv(ws, 'about_cta_text', 'Inspired by the MIT Media Lab model ("Demo or Die").')

    # 2. FACILITIES -> EDUCATION Sheet (Hardware)
    if 'EDUCATION' in wb.sheetnames:
        ws = wb['EDUCATION']
        # Locate HARDWARE_INVENTORY_START
        start_row = 0
        end_row = 0
        for i, row in enumerate(ws.iter_rows(), 1):
            val = row[0].value
            if val == 'HARDWARE_INVENTORY_START':
                start_row = i
            if val == 'HARDWARE_INVENTORY_END':
                end_row = i
        
        if start_row and end_row:
            # Clear existing inventory rows
            ws.delete_rows(start_row + 2, end_row - start_row - 2) # Keep header
            # Insert new inventory
            hardware_items = [
                ['HTC Vive Pro', 'Fleet', 'VR Headset', 'Available'],
                ['Oculus Quest', 'Fleet', 'VR Headset', 'Available'],
                ['Microsoft HoloLens', 'Mixed Reality', 'AR/MR', 'Available'],
                ['OptiTrack', 'Mocap System', 'Motion Capture', 'Lab Only'],
                ['Kat Walk Mini', '1', 'Omni-Treadmill', 'Lab Only'],
                ['Nvidia DGX Station', '1', 'AI Supercomputer', 'Research'],
                ['Formlabs & Lynxter', 'Various', '3D Printers', 'FabLab'],
                ['Robotic Arms', 'Various', 'Robotics', 'FabLab'],
                ['Embroidery Machine', '1', 'Soft Robotics', 'FabLab']
            ]
            ws.insert_rows(start_row + 2, len(hardware_items))
            for i, item in enumerate(hardware_items):
                r = start_row + 2 + i
                ws.cell(row=r, column=1, value=item[0]) # Equipment
                ws.cell(row=r, column=2, value=item[1]) # Quantity/Type
                ws.cell(row=r, column=3, value=item[2]) # Entity/Desc
                ws.cell(row=r, column=4, value=item[3]) # Contact/Status

        set_kv(ws, 'hardware_intro', 'The lab (specifically the 4D Space and DVIC areas) is equipped with industrial-grade hardware for prototyping and development.')

    # 3. RESEARCH PROJECTS -> RESEARCH Sheet
    if 'RESEARCH' in wb.sheetnames:
        ws = wb['RESEARCH']
        # Locate PILLARS_START
        start_row = 0
        end_row = 0
        for i, row in enumerate(ws.iter_rows(), 1):
            val = row[0].value
            if val == 'RESEARCH_PILLARS_START': start_row = i
            if val == 'RESEARCH_PILLARS_END': end_row = i
        
        if start_row and end_row:
            # Clear existing pillars
            ws.delete_rows(start_row + 1, end_row - start_row - 1)
            # Insert new pillars based on provided text
            pillars = [
                ['ReMirrorFugue (Xiao Xiao)', 'Investigates emotional presence in virtual environments|Asynchronous communication in VR'],
                ['Violence Detection (P. Lefebvre)', 'Thermal Imaging and Motion Analysis|Detect violent behaviors in public spaces|Privacy-preserving security'],
                ['Mixed-Reality Retail (I. Khelladi)', 'Phygital stores analysis|Consumer behavior tracking|3D product hologram interaction'],
                ['Human-Avatar Interaction (A. Azough)', 'AI analysis of human-avatar interaction nuances|Real humans vs Digital avatars']
            ]
            ws.insert_rows(start_row + 1, len(pillars))
            for i, p in enumerate(pillars):
                r = start_row + 1 + i
                ws.cell(row=r, column=1, value=p[0])
                ws.cell(row=r, column=2, value=p[1])

        set_kv(ws, 'research_intro', 'Research at DVIC is highly active, often presented at the De Vinci Festival or DIVE workshop. We bridge hard engineering with design and social sciences.')

    # 4. KEY EVENTS -> EVENTS Sheet
    if 'EVENTS' in wb.sheetnames:
        ws = wb['EVENTS']
        set_kv(ws, 'events_main_title', 'DIVE (De Vinci Immersive Technologies & Visual Engineering)')
        set_kv(ws, 'events_tagline', 'The flagship annual research workshop')
        set_kv(ws, 'events_date_label', 'June 17, 2025')
        set_kv(ws, 'events_location', 'Arche Campus, 47 Boulevard de Pesaro, 92000 Nanterre')
        set_kv(ws, 'events_summary', 'Featuring keynotes from Arts et Métiers and demos of student projects.')
        
        # Highlights
        start_row = 0
        for i, row in enumerate(ws.iter_rows(), 1):
             if row[0].value == 'HIGHLIGHTS_START': start_row = i; break
        if start_row:
            ws.cell(row=start_row+1, column=1, value='Flagship annual research workshop (DIVE25)')
            ws.cell(row=start_row+2, column=1, value='Keynotes from Arts et Métiers')
            ws.cell(row=start_row+3, column=1, value='Immersive Project Awards at De Vinci Festival')

    # 5. CONTACTS -> CONTACTS Sheet (Team)
    if 'CONTACTS' in wb.sheetnames:
        ws = wb['CONTACTS']
        set_kv(ws, 'contact_address_long', 'Arche Campus, 47 Boulevard de Pesaro, 92000 Nanterre (Paris La Défense)')
        set_kv(ws, 'contact_email_intro', 'General Inquiry & Admissions:')
        set_kv(ws, 'contact_email', 'international.admission@devinci.fr')

        # Team List
        start_row = 0
        end_row = 0
        for i, row in enumerate(ws.iter_rows(), 1):
            val = row[0].value
            if val == 'TEAM_LIST_START': start_row = i
            if val == 'TEAM_LIST_END': end_row = i
        
        if start_row and end_row:
            # Delete existing placeholder team
            ws.delete_rows(start_row + 2, end_row - start_row - 2)
            # Add specific people
            team = [
                ['Dr. Xiao Xiao', '', 'Director (IFT) / Creative Tech', 'xiao.xiao@devinci.fr', 'images/xiao.jpg'],
                ['Francesco Salvarani', '', 'Director of Research (ESILV)', 'francesco.salvarani@devinci.fr', 'images/francesco.jpg'],
                ['Insaf Khelladi', '', 'Lead Researcher (EMLV)', 'insaf.khelladi@devinci.fr', 'images/insaf.jpg'],
                ['Ahmed Azough', '', 'Faculty Mentor / Research', 'ahmed.azough@devinci.fr', 'images/ahmed.jpg']
            ]
            ws.insert_rows(start_row + 2, len(team))
            for i, member in enumerate(team):
                r = start_row + 2 + i
                ws.cell(row=r, column=1, value=member[0])
                ws.cell(row=r, column=2, value=member[1])
                ws.cell(row=r, column=3, value=member[2])
                ws.cell(row=r, column=4, value=member[3])
                ws.cell(row=r, column=5, value=member[4])

    wb.save(file_path)
    print("Database populated with full lab info.")

if __name__ == "__main__":
    populate_database()
