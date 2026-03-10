import calendar
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# TO RUN:
# 1. Ensure file is NOT named 'calendar.py'
# 2. pip install reportlab
# 3. python summer_linear.py

def generate_linear_summer(output_file="Summer_2026_Continuous.pdf"):
    c = canvas.Canvas(output_file, pagesize=letter)
    width, height = letter

    # Configuration
    year = 2026
    months = [5, 6, 7, 8, 9]
    margin = 40
    week_col_width = 40
    day_col_width = (width - margin * 2 - week_col_width) / 7
    row_height = 22  # Adjusted for portrait fit

    # Headers
    headers = ["WEEK", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    c.setFont("Helvetica-Bold", 10)
    for i, text in enumerate(headers):
        x = margin + (i * day_col_width if i > 0 else 0)
        c.drawCentredString(x + (week_col_width/2 if i==0 else day_col_width/2), height - margin + 10, text)

    y = height - margin - row_height
    cal = calendar.Calendar(firstweekday=0)

    for month in months:
        month_weeks = cal.monthdayscalendar(year, month)

        for week in month_weeks:
            # Calculate ISO week number using the first non-zero day in the week
            sample_day = next(d for d in week if d != 0)
            week_num = calendar.datetime.date(year, month, sample_day).isocalendar()[1]

            # 1. Draw Week Number Column
            c.setStrokeColorRGB(0.8, 0.8, 0.8)
            c.rect(margin, y, week_col_width, row_height)
            c.setFont("Helvetica-Bold", 9)
            c.drawCentredString(margin + week_col_width/2, y + 7, str(week_num))

            # 2. Draw Day Columns
            for i, day in enumerate(week):
                x = margin + week_col_width + (i * day_col_width)
                c.setStrokeColorRGB(0.8, 0.8, 0.8)
                c.rect(x, y, day_col_width, row_height)

                if day != 0:
                    # Special formatting for the 1st of the month
                    if day == 1:
                        display_text = f"1 {calendar.month_name[month][:3]}"
                        c.setFont("Helvetica-Bold", 8)
                    else:
                        display_text = str(day)
                        c.setFont("Helvetica", 8)

                    c.setFillColorRGB(0.2, 0.2, 0.2)
                    c.drawString(x + 4, y + row_height - 12, display_text)

            y -= row_height

            # Simple overflow protection for one page
            if y < margin:
                break
        if y < margin:
            break

    c.save()
    print(f"Success! {output_file} generated.")

if __name__ == "__main__":
    generate_linear_summer()