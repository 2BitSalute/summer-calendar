import calendar
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import date, timedelta

# TO RUN:
# 1. Name this 'summer_horizon.py'
# 2. pip install reportlab
# 3. python summer_horizon.py

def generate_true_linear_summer(output_file="Summer_2026_Continuous_Horizon.pdf"):
    c = canvas.Canvas(output_file, pagesize=letter)
    width, height = letter

    # Configuration
    start_date = date(2026, 5, 1)
    end_date = date(2026, 9, 30)
    margin = 40
    week_col_width = 35
    day_col_width = (width - margin * 2 - week_col_width) / 7
    row_height = 28 # Spacious for pencil notes

    # Header Setup
    headers = ["WEEK", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    c.setFont("Helvetica-Bold", 9)
    header_y = height - margin
    for i, text in enumerate(headers):
        x = margin + (i * day_col_width if i > 0 else 0)
        c.drawCentredString(x + (week_col_width/2 if i==0 else day_col_width/2), header_y + 8, text)

    # Start calculating from the Monday of the first week
    # weekday() returns 0 for Mon, 6 for Sun
    current_date = start_date - timedelta(days=start_date.weekday())
    y = header_y - row_height

    while current_date <= end_date:
        # 1. Draw Week Number (ISO)
        week_num = current_date.isocalendar()[1]
        c.setStrokeColorRGB(0.85, 0.85, 0.85)
        c.setLineWidth(0.5)
        c.rect(margin, y, week_col_width, row_height)
        c.setFont("Helvetica-Bold", 8)
        c.setFillColorRGB(0.5, 0.5, 0.5)
        c.drawCentredString(margin + week_col_width/2, y + (row_height/2) - 3, str(week_num))

        # 2. Draw the 7 Days of this Week
        for i in range(7):
            x = margin + week_col_width + (i * day_col_width)
            c.setStrokeColorRGB(0.85, 0.85, 0.85)
            c.rect(x, y, day_col_width, row_height)

            # Only label days within our May-Sept range
            if start_date <= current_date <= end_date:
                if current_date.day == 1:
                    display_text = f"1 {current_date.strftime('%b')}"
                    c.setFont("Helvetica-Bold", 7)
                else:
                    display_text = str(current_date.day)
                    c.setFont("Helvetica", 7)

                c.setFillColorRGB(0.4, 0.4, 0.4)
                text_width = c.stringWidth(display_text, "Helvetica", 7)
                # Right-aligned in the corner
                c.drawString(x + day_col_width - text_width - 4, y + row_height - 10, display_text)

            current_date += timedelta(days=1)

        y -= row_height
        if y < margin: # Prevent spillover
            break

    c.save()
    print(f"Success! {output_file} generated.")

if __name__ == "__main__":
    generate_true_linear_summer()