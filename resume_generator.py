import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT

class ResumeGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Resume Generator - PDF Edition")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f0f0")
        
        # Create generated_resumes folder if it doesn't exist (with absolute path)
        self.output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated_resumes")
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # Title
        title_label = tk.Label(root, text="📄 Professional Resume Generator", 
                              font=("Arial", 20, "bold"), 
                              bg="#f0f0f0", 
                              fg="#2c3e50")
        title_label.pack(pady=15)
        
        # Create form fields
        self.create_form()
        
        # Buttons
        button_frame = tk.Frame(root, bg="#f0f0f0")
        button_frame.pack(pady=15)
        
        generate_btn = tk.Button(button_frame, text="🎯 Generate PDF Resume", 
                                 command=self.generate_resume, 
                                 bg="#27ae60", fg="white", 
                                 font=("Arial", 12, "bold"),
                                 padx=20, pady=10,
                                 cursor="hand2")
        generate_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(button_frame, text="🗑️ Clear Form", 
                             command=self.clear_form, 
                             bg="#e74c3c", fg="white", 
                             font=("Arial", 12, "bold"),
                             padx=20, pady=10,
                             cursor="hand2")
        clear_btn.pack(side=tk.LEFT, padx=5)
    
    def create_form(self):
        # Frame for form
        form_frame = tk.Frame(self.root, bg="#f0f0f0")
        form_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Name
        tk.Label(form_frame, text="Full Name:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(form_frame, width=40, font=("Arial", 10))
        self.name_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Email
        tk.Label(form_frame, text="Email:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=5)
        self.email_entry = tk.Entry(form_frame, width=40, font=("Arial", 10))
        self.email_entry.grid(row=1, column=1, pady=5, padx=10)
        
        # Phone
        tk.Label(form_frame, text="Phone:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=5)
        self.phone_entry = tk.Entry(form_frame, width=40, font=("Arial", 10))
        self.phone_entry.grid(row=2, column=1, pady=5, padx=10)
        
        # Education
        tk.Label(form_frame, text="Education:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=3, column=0, sticky="nw", pady=5)
        self.education_text = scrolledtext.ScrolledText(form_frame, width=40, height=4, font=("Arial", 9))
        self.education_text.grid(row=3, column=1, pady=5, padx=10)
        
        # Skills
        tk.Label(form_frame, text="Skills:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=4, column=0, sticky="nw", pady=5)
        self.skills_text = scrolledtext.ScrolledText(form_frame, width=40, height=4, font=("Arial", 9))
        self.skills_text.grid(row=4, column=1, pady=5, padx=10)
        
        # Experience
        tk.Label(form_frame, text="Experience:", font=("Arial", 10, "bold"), bg="#f0f0f0").grid(row=5, column=0, sticky="nw", pady=5)
        self.experience_text = scrolledtext.ScrolledText(form_frame, width=40, height=4, font=("Arial", 9))
        self.experience_text.grid(row=5, column=1, pady=5, padx=10)
    
    def generate_resume(self):
        # Get all data
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        education = self.education_text.get("1.0", tk.END).strip()
        skills = self.skills_text.get("1.0", tk.END).strip()
        experience = self.experience_text.get("1.0", tk.END).strip()
        
        # Validate
        if not name:
            messagebox.showerror("Error", "Please enter your name!")
            return
        
        # Generate PDF with absolute path
        filename = os.path.join(self.output_dir, f"resume_{name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf")
        
        try:
            # Ensure directory exists before creating file
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            self.create_pdf_resume(filename, name, email, phone, education, skills, experience)
            messagebox.showinfo("Success", f"✅ PDF Resume generated successfully!\n\nSaved as:\n{filename}")
            
            # Ask if user wants to open the file
            open_file = messagebox.askyesno("Open File", "Would you like to open the PDF now?")
            if open_file:
                os.startfile(filename)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PDF: {str(e)}\n\nPath: {filename}")
    
    def create_pdf_resume(self, filename, name, email, phone, education, skills, experience):
        # Create PDF document
        doc = SimpleDocTemplate(filename, pagesize=letter,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=18)
        
        # Container for PDF elements
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#2980b9'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=12,
            leading=14
        )
        
        # Add name (Title)
        elements.append(Paragraph(name.upper(), title_style))
        
        # Add contact info
        contact_info = f"{email} | {phone}"
        contact_style = ParagraphStyle(
            'Contact',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#7f8c8d'),
            alignment=TA_CENTER,
            spaceAfter=20
        )
        elements.append(Paragraph(contact_info, contact_style))
        
        # Add horizontal line
        elements.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#3498db'), spaceBefore=10, spaceAfter=20))
        
        # Education Section
        if education:
            elements.append(Paragraph("EDUCATION", heading_style))
            elements.append(Paragraph(education.replace('\n', '<br/>'), normal_style))
            elements.append(Spacer(1, 0.2*inch))
        
        # Skills Section
        if skills:
            elements.append(Paragraph("SKILLS", heading_style))
            # Format skills as bullet points if separated by commas or newlines
            skills_list = [s.strip() for s in skills.replace('\n', ',').split(',') if s.strip()]
            for skill in skills_list:
                elements.append(Paragraph(f"• {skill}", normal_style))
            elements.append(Spacer(1, 0.2*inch))
        
        # Experience Section
        if experience:
            elements.append(Paragraph("EXPERIENCE", heading_style))
            elements.append(Paragraph(experience.replace('\n', '<br/>'), normal_style))
            elements.append(Spacer(1, 0.2*inch))
        
        # Add footer
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#95a5a6'),
            alignment=TA_CENTER
        )
        elements.append(Spacer(1, 0.5*inch))
        elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#bdc3c7')))
        elements.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y')}", footer_style))
        
        # Build PDF
        doc.build(elements)
    
    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.education_text.delete("1.0", tk.END)
        self.skills_text.delete("1.0", tk.END)
        self.experience_text.delete("1.0", tk.END)
        messagebox.showinfo("Cleared", "Form cleared successfully!")