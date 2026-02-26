from fpdf import FPDF

class ResumePDF(FPDF):
    def header(self):
     
        # Name
        self.set_font("Arial", "B", 24)
        self.cell(0, 10, "John Doe", ln=True, align="C")
        
        # Contact Info
        self.set_font("Arial", "", 10)
        self.cell(0, 5, "123-456-7890 | email@example.com", ln=True, align="C")
        
        # Links
        self.set_font("Arial", "", 10)
        self.set_text_color(0, 0, 255) # Blue for links
        # Calculate width to center two links with separator
        full_text = "https://github.com/johndoe | https://www.linkedin.com/in/johndoe/"
        w = self.get_string_width(full_text)
        self.set_x((210 - w) / 2)
        
        self.cell(self.get_string_width("https://github.com/johndoe"), 5, "https://github.com/johndoe", link="https://github.com/johndoe", ln=0)
        self.set_text_color(0, 0, 0) # Black for separator
        self.cell(self.get_string_width(" | "), 5, " | ", ln=0)
        self.set_text_color(0, 0, 255) # Blue for link
        self.cell(self.get_string_width("https://www.linkedin.com/in/johndoe/"), 5, "https://www.linkedin.com/in/johndoe/", link="https://www.linkedin.com/in/johndoe/", ln=1)
        
        self.set_text_color(0, 0, 0) # Reset to black
        self.ln(3)

    def section_title(self, title):
        # Prevent section titles from being orphaned at the bottom of a page
        # Check if there is less than 15mm of space left
        if self.get_y() > self.h - self.b_margin - 15:
            self.add_page()
        self.set_font("Arial", "B", 12)
        self.set_fill_color(220, 220, 220) # Light gray background
        self.cell(0, 6, title.upper(), ln=True, fill=False, border="B")
        self.ln(1)

    def entry_header(self, title, subtitle, date):
        # Prevent entry headers from being orphaned at the bottom of a page
        # Check if there is less than 15mm of space left (for header + one bullet)
        if self.get_y() > self.h - self.b_margin - 15:
            self.add_page()
        self.set_font("Arial", "B", 10)
        self.cell(100, 5, title, ln=0)
        self.set_font("Arial", "I", 10)
        self.cell(0, 5, date, ln=1, align="R")
        if subtitle:
            self.set_font("Arial", "I", 10)
            self.cell(0, 5, subtitle, ln=1)

    def bullet_point(self, text):
        self.set_font("Arial", "", 10)
        self.cell(5) # Indent
        if ": " in text:
            title, content = text.split(": ", 1)
            self.write(5, "- ")
            self.set_font("Arial", "B", 10)
            self.write(5, f"{title}: ")
            self.set_font("Arial", "", 10)
            self.write(5, content)
            self.ln()
        else:
            self.multi_cell(0, 5, f"- {text}")
        self.ln(1)

    def skill_item(self, category, items):
        # Check if we are close to the bottom of the page to avoid orphaning the category.
        # This ensures the category and at least part of its items appear together.
        if self.get_y() > self.h - self.b_margin - 10: # Check if less than 10mm space is left
            self.add_page()
        self.set_font("Arial", "B", 10)
        self.cell(30, 5, category + ":", ln=0)
        self.set_font("Arial", "", 10)
        self.multi_cell(0, 5, items)

pdf = ResumePDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# Professional Summary
pdf.section_title("Professional Summary")
pdf.set_font("Arial", "", 10)
summary_text = ("Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
                "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
                "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.")
pdf.multi_cell(0, 5, summary_text)
pdf.ln(2)

# Experience
pdf.section_title("Experience")
pdf.entry_header("Company Name", "Job Title", "Jan 2020 - Present")
pdf.bullet_point("Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
pdf.bullet_point("Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.")
pdf.bullet_point("Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.")
pdf.bullet_point("Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.")
pdf.ln(2)

# Projects
pdf.section_title("Projects")
pdf.entry_header("Project Name", "Stack: Python, SQL, Docker", "Jan 2023")
pdf.bullet_point("Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
pdf.bullet_point("Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.")
pdf.bullet_point("Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.")
pdf.ln(2)

# Education
pdf.section_title("Education")
pdf.entry_header("University Name", "Bachelor of Science in Computer Science", "Jan 2024")
pdf.cell(0, 5, "City, State", ln=1)
pdf.ln(2)
pdf.entry_header("Bootcamp/Certificate", "Certificate of Completion", "Jan 2020 - Mar 2020")
pdf.cell(0, 5, "City, State", ln=1)
pdf.ln(2)

# Skills
pdf.section_title("Skills")
skills_data = [
    ("Category 1", "Skill A, Skill B, Skill C, Skill D"),
    ("Category 2", "Skill E, Skill F, Skill G, Skill H, Skill I"),
    ("Category 3", "Skill J, Skill K, Skill L, Skill M"),
    ("Category 4", "Skill N, Skill O, Skill P, Skill Q"),
    ("Category 5", "Skill R, Skill S, Skill T, Skill U")
]

for category, items in skills_data:
    pdf.skill_item(category, items)

# Output
pdf_output_path = "insert_file_name_here.pdf"
pdf.output(pdf_output_path)
print(pdf_output_path)