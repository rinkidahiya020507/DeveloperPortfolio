from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import inch

doc = SimpleDocTemplate(
    "Portfolio/resume.pdf",
    pagesize=A4,
    rightMargin=45, leftMargin=45,
    topMargin=40, bottomMargin=40
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Name", parent=styles["Title"],
                          alignment=TA_CENTER, fontSize=22,
                          textColor=colors.HexColor("#17365D")))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"],
                          fontSize=12, textColor=colors.HexColor("#17365D"),
                          spaceBefore=10, spaceAfter=4))
styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"],
                          fontSize=9, leading=13, spaceAfter=4))

story = [
    Paragraph("RINKI DAHIYA", styles["Name"]),
    Paragraph("Gurugram, Haryana | rinkidahiya020507@gmail.com",
              styles["BodySmall"]),
    Spacer(1, 8),

    Paragraph("PROFESSIONAL SUMMARY", styles["Section"]),
    Paragraph("First-year B.Tech Computer Science and Engineering student "
              "interested in software development, programming, and "
              "problem-solving. Building practical skills through academic "
              "work and personal projects.", styles["BodySmall"]),

    Paragraph("EDUCATION", styles["Section"]),
    Paragraph("<b>B.Tech – Computer Science and Engineering</b><br/>"
              "K.R. Mangalam University<br/>"
              "Expected graduation: 2029", styles["BodySmall"]),

    Paragraph("TECHNICAL SKILLS", styles["Section"]),
    Paragraph("Linux • Bash/Shell Scripting • Git • GitHub • Python "
              "fundamentals • HTML/CSS fundamentals", styles["BodySmall"]),

    Paragraph("PROJECTS", styles["Section"]),
    Paragraph("<b>DeveloperPortfolio</b><br/>"
              "Created a GitHub portfolio project demonstrating Linux "
              "commands, shell scripting, API data retrieval, JSON files, "
              "and documentation.", styles["BodySmall"]),

    Paragraph("AREAS OF INTEREST", styles["Section"]),
    Paragraph("Software Development • Problem Solving • Web Development "
              "• Computer Science Fundamentals", styles["BodySmall"]),

    Paragraph("STRENGTHS", styles["Section"]),
    Paragraph("Quick learner • Consistent • Willingness to learn new "
              "technologies • Teamwork", styles["BodySmall"]),
]

doc.build(story)
print("Resume PDF created successfully!")
