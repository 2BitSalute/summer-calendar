import calendar
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import date

# TO RUN:
# 1. Ensure file is NOT named 'calendar.py'
# 2. pip install reportlab
# 3. python summer_final.py

def generate_spacious_summer(output_file="Summer_2026_Fridge_Planner.pdf"):
    c = canvas.Canvas(output_file, pagesize=letter)
    width, height = letter

    # Configuration - Taller rows for more note space
    year = 2026
    months = [5, 6, 7, 8, 9]
    margin = 40
    week_col_width = 35
    day_col_width = (width - margin * 2 - week_col_width) / 7
    row_height = 30  # Increased for pencil notes

    # Header Setup
    headers = ["WEEK", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    c.setFont("Helvetica-Bold", 9)
    header_y = height - margin

    for i, text in enumerate(headers):
        x = margin + (i * day_col_width if i > 0 else 0)
        c.drawCentredString(x + (week_col_width/2 if i==0 else day_col_width/2), header_y + 8, text)

    y = header_y - row_height
    cal = calendar.Calendar(firstweekday=0)

    for month in months:
        month_weeks = cal.monthdayscalendar(year, month)

        for week in month_weeks:
            # Get ISO week number
            sample_day = next(d for d in week if d != 0)
            week_num = date(year, month, sample_day).isocalendar()[1]

            # Draw Week Number Column
            c.setStrokeColorRGB(0.85, 0.85, 0.85)
            c.setLineWidth(0.5)
            c.rect(margin, y, week_col_width, row_height)
            c.setFont("Helvetica-Bold", 8)
            c.setFillColorRGB(0.5, 0.5, 0.5) # De-emphasized week number
            c.drawCentredString(margin + week_col_width/2, y + (row_height/2) - 4, str(week_num))

            # Draw Day Columns
            for i, day in enumerate(week):
                x = margin + week_col_width + (i * day_col_width)
                c.setStrokeColorRGB(0.85, 0.85, 0.85)
                c.rect(x, y, day_col_width, row_height)

                if day != 0:
                    # Date Logic
                    if day == 1:
                        display_text = f"1 {calendar.month_name[month][:3]}"
                        c.setFont("Helvetica-Bold", 7)
                    else:
                        display_text = str(day)
                        c.setFont("Helvetica", 7)

                    # Right-align in the top corner
                    c.setFillColorRGB(0.4, 0.4, 0.4)
                    text_width = c.stringWidth(display_text, "Helvetica", 7)
                    c.drawString(x + day_col_width - text_width - 4, y + row_height - 10, display_text)

            y -= row_height

            # Stop if we run out of page space
            if y < margin:
                break
        if y < margin:
            break

    c.save()
    print(f"Success! '{output_file}' created with spacious rows.")

if __name__ == "__main__":
    generate_spacious_summer()