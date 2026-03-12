from config import *

def build_header(ws):
    ws.cell(row=1, column=1, value="Pracownik").font = header_font
    ws.cell(row=1, column=1).fill = name_fill
    ws.cell(row=1, column=1).alignment = left_center
    ws.cell(row=2, column=1).fill = name_fill

    for col in range(1, num_days + 1):
        weekday = calendar.weekday(year, month, col)
        is_weekend = weekday >= 5

        c1 = ws.cell(row=1, column=col + 1, value=col)
        c2 = ws.cell(row=2, column=col + 1, value=weekday_names[weekday])

        for c in (c1, c2):
            c.font = header_font
            c.alignment = center
            c.border = border
            c.fill = weekend_fill if is_weekend else header_fill

def build_summary_headers(ws):
    headers = ["Suma h", "D", "N"]
    for i, header in enumerate(headers):
        c = ws.cell(row=1, column=summary_col + i, value=header)
        c.font = header_font
        c.alignment = center
        c.border = border
        c.fill = header_fill
    for i in range(3):
        c = ws.cell(row=2, column=summary_col + i)
        c.fill = header_fill
        c.border = border

def build_summary_rows(ws):
    last_col = ws.cell(row=1, column=num_days + 1).column_letter
    for r in range(3, len(staff) + 3):
        data_range = f"B{r}:{last_col}{r}"
        ws.cell(row=r, column=summary_col).value = f'=COUNTIF({data_range},"D")*12+COUNTIF({data_range},"N")*12'
        ws.cell(row=r, column=summary_col + 1).value = f'=COUNTIF({data_range},"D")'
        ws.cell(row=r, column=summary_col + 2).value = f'=COUNTIF({data_range},"N")'
        for i in range(3):
            c = ws.cell(row=r, column=summary_col + i)
            c.font = cell_font
            c.alignment = center
            c.border = border

def build_daily_totals(ws):
    summary_row = len(staff) + 3
    for row_offset, label in enumerate(["osoby na D", "osoby na N"]):
        c = ws.cell(row=summary_row + row_offset, column=1, value=label)
        c.font = header_font
        c.fill = name_fill
        c.alignment = left_center
        c.border = border
    for col in range(1, num_days + 1):
        col_letter = ws.cell(row=1, column=col + 1).column_letter
        data_range = f"{col_letter}3:{col_letter}{len(staff) + 2}"
        for row_offset, symbol in enumerate(["D", "N"]):
            c = ws.cell(row=summary_row + row_offset, column=col + 1)
            c.value = f'=COUNTIF({data_range},"{symbol}")'
            c.font = cell_font
            c.alignment = center
            c.border = border

def set_dimensions(ws):
    ws.column_dimensions["A"].width = 12
    for col in range(2, num_days + 2):
        col_letter = ws.cell(row=1, column=col).column_letter
        ws.column_dimensions[col_letter].width = 4.2

    for r in range(1, len(staff) + 5):
        ws.row_dimensions[r].height = 18

    ws.freeze_panes = "B1"

def fill_schedule(ws, schedule):
    for r, person in enumerate(staff, start=3):
        name_cell = ws.cell(row=r, column=1, value=person)
        name_cell.font = Font(name="Arial", size=8, bold=True)
        name_cell.fill = name_fill
        name_cell.alignment = left_center
        name_cell.border = border
        
        for day in range(1, num_days + 1):
            c = ws.cell(row=r, column=day + 1)
            c.value = schedule[person][day]
            c.font = Font(name="Arial", size=8, bold=True)
            c.alignment = center
            c.border = border
            if schedule[person][day] == "D":
                c.fill = d_fill
                c.font = Font(name="Arial", size=9, bold=True, color="375623")
            elif schedule[person][day] == "N":
                c.fill = n_fill
                c.font = Font(name="Arial", size=9, bold=True, color="1F4E79")
            else:
                c.font = Font(name="Arial", size=9, bold=True)