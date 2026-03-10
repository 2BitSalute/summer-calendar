import calendar
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas

# TO RUN:
# 1. Ensure file is NOT named 'calendar.py' (e.g., use 'summer_layout.py')
# 2. pip install reportlab
# 3. python summer_layout.py

def draw_month(c, year, month, x_offset, y_offset, box_width, box_height):
    cal = calendar.Calendar(firstweekday=0) # Monday start
    month_days = cal.monthdayscalendar(year, month)

    # Month Title
    c.setFont("Helvetica-Bold", 12)
    c.setFillColorRGB(0, 0, 0)
    c.drawString(x_offset, y_offset + 10, calendar.month_name[month])

    num_weeks = len(month_days)
    cell_width = box_width / 7
    cell_height = box_height / 6 # Standardize to 6 weeks to keep boxes uniform

    for r, week in enumerate(month_days):
        for d, day in enumerate(week):
            x = x_offset + (d * cell_width)
            y = y_offset - ((r + 1) * cell_height)

            # Draw Box (Light gray for pencil)
            c.setStrokeColorRGB(0.8, 0.8, 0.8)
            c.setLineWidth(0.5)
            c.rect(x, y, cell_width, cell_height)

            if day != 0:
                c.setFillColorRGB(0.3, 0.3, 0.3)
                c.setFont("Helvetica", 8)
                c.drawString(x + 3, y + cell_height - 10, str(day))

def generate_summer_grid(output_file="Summer_2026_Fridge.pdf"):
    c = canvas.Canvas(output_file, pagesize=landscape(letter))
    width, height = landscape(letter)

    # Layout Config: 3 columns, 2 rows
    margin = 50
    gap = 30
    col_width = (width - (2 * margin) - (2 * gap)) / 3
    row_height = (height - (2 * margin) - gap) / 2.5

    months = [5, 6, 7, 8, 9]
    year = 2026

    for i, month in enumerate(months):
        col = i % 3
        row = i // 3

        x = margin + (col * (col_width + gap))
        y = height - margin - (row * (row_height + gap + 20))

        draw_month(c, year, month, x, y, col_width, row_height)

    # Add a blank "Core Principles" box in the 6th slot
    x_notes = margin + (2 * (col_width + gap))
    y_notes = height - margin - (1 * (row_height + gap + 20))

    c.setStrokeColorRGB(0.7, 0.7, 0.7)
    c.rect(x_notes, y_notes - row_height, col_width, row_height)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x_notes, y_notes + 10, "Summer Principles")

    c.save()
    print(f"Success! {output_file} generated.")

if __name__ == "__main__":
    generate_summer_grid()