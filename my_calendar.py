from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
import calendar

def generate_summer_calendar(output_file="Summer_2026_Grid.pdf"):
    c = canvas.Canvas(output_file, pagesize=landscape(letter))
    width, height = landscape(letter)

    # Configuration
    months = [5, 6, 7, 8, 9]  # May to September
    year = 2026
    margin = 40
    row_height = (height - (2 * margin)) / len(months)
    col_width = (width - (2 * margin)) / 7

    c.setFont("Helvetica-Bold", 14)
    c.drawString(margin, height - 30, f"Summer {year} Overview")

    current_y = height - margin

    for month in months:
        # Draw Month Name
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margin - 35, current_y - (row_height / 2), calendar.month_name[month][:3])

        # Get month data (matrix of weeks)
        month_calendar = calendar.monthcalendar(year, month)

        # Draw Grid for the month
        for r, week in enumerate(month_calendar):
            for d, day in enumerate(week):
                x = margin + (d * col_width)
                y = current_y - row_height

                # Draw box
                c.setStrokeColorRGB(0.8, 0.8, 0.8) # Light gray for pencil visibility
                c.rect(x, y, col_width, row_height)

                # Draw day number
                if day != 0:
                    c.setFillColorRGB(0, 0, 0)
                    c.setFont("Helvetica", 9)
                    c.drawString(x + 5, y + row_height - 12, str(day))

        current_y -= row_height

    c.save()
    print(f"Success! '{output_file}' created.")

if __name__ == "__main__":
    generate_summer_calendar()