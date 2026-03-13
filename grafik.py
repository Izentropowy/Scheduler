from calendar import weekday

from config import *

def set_dimensions(ws):
    ws.column_dimensions["A"].width = 12
    for col in range(FIRST_DAY_COL, num_days + FIRST_DAY_COL):
        col_letter = ws.cell(row=HEADER_ROW, column=col).column_letter
        ws.column_dimensions[col_letter].width = 5.5

    for r in range(TITLE_ROW, len(staff) + DATA_START_ROW + 1):
        ws.row_dimensions[r].height = 18

    ws.row_dimensions[TITLE_ROW].height = 24
    ws.freeze_panes = "B2"

def style_cell(c, font=None, fill=None, alignment=None, border_style=border):
    if font:
        c.font = font
    if fill:
        c.fill = fill
    if alignment:
        c.alignment = alignment
    if border_style:
        c.border = border_style

def build_title(ws):
    c = ws.cell(row=TITLE_ROW, column=1, value=f"GRAFIK PRACY — {month_name}")
    c.font = title_font
    c.fill = title_fill
    c.alignment = center
    ws.row_dimensions[TITLE_ROW].height = 24
    ws.merge_cells(start_row=TITLE_ROW, start_column=1, end_row=TITLE_ROW, end_column=summary_col - 1)

def build_header(ws):
    c = ws.cell(row=HEADER_ROW, column=1, value="Pracownik")
    style_cell(c, font=header_font, fill=name_fill, alignment=left_center)
    ws.cell(row=DAYS_ROW, column=1).fill = name_fill

    for col in range(1, num_days + 1):
        weekday = calendar.weekday(year, month, col)
        fill = weekend_fill if weekday >= 5 else header_fill

        c1 = ws.cell(row=HEADER_ROW, column=col + FIRST_DAY_COL - 1, value=col)
        c2 = ws.cell(row=DAYS_ROW, column=col + FIRST_DAY_COL - 1, value=weekday_names[weekday])
        ws.merge_cells(start_row=HEADER_ROW, start_column=FIRST_DAY_COL - 1, end_row=DAYS_ROW, end_column=FIRST_DAY_COL - 1)
        for c in (c1, c2):
            style_cell(c, font=header_font, fill=fill, alignment=center)

def build_summary_headers(ws):
    headers = ["Suma", "Dniówki (D)", "Nocki (N)"]
    for i, header in enumerate(headers):
        c = ws.cell(row=HEADER_ROW, column=summary_col + i, value=header)
        style_cell(c, font=header_font, fill=summary_fill, alignment=center)
        ws.cell(row=DAYS_ROW, column=summary_col + i).border = border
        ws.merge_cells(start_row=HEADER_ROW, start_column=summary_col + i, end_row=DAYS_ROW, end_column=summary_col + i)

def build_summary_rows(ws):
    last_col = ws.cell(row=DAYS_ROW, column=num_days + 1).column_letter
    fills = [total_fill, summary_d_fill, summary_n_fill]
    for r, person in enumerate(staff, start=DATA_START_ROW):
        data_range = f"B{r}:{last_col}{r}"
        ws.cell(row=r, column=summary_col).value = f'=COUNTIF({data_range},"D")*12+COUNTIF({data_range},"N")*12'
        ws.cell(row=r, column=summary_col + 1).value = f'=COUNTIF({data_range},"D")'
        ws.cell(row=r, column=summary_col + 2).value = f'=COUNTIF({data_range},"N")'
        for i, fill in enumerate(fills):
            c = ws.cell(row=r, column=summary_col + i)
            style_cell(c, font=cell_font, fill=fill, alignment=center)

def build_daily_totals(ws):
    summary_row = len(staff) + DATA_START_ROW
    c = ws.cell(row=summary_row, column=1, value="Na zmianie")
    style_cell(c, font=header_font, fill=name_fill, alignment=left_center)

    for col in range(1, num_days + 1):
        col_letter = ws.cell(row=HEADER_ROW, column=col + FIRST_DAY_COL - 1).column_letter
        data_range = f"{col_letter}{DATA_START_ROW}:{col_letter}{len(staff) + DATA_START_ROW - 1}"
        c = ws.cell(row=summary_row, column=col + FIRST_DAY_COL - 1)
        c.value = f'="D:"&COUNTIF({data_range},"D")&" N:"&COUNTIF({data_range},"N")'
        style_cell(c, font=total_font, fill=total_fill, alignment=center)

def fill_names(ws):
    for r, person in enumerate(staff, start=DATA_START_ROW):
        c = ws.cell(row=r, column=1, value=person)
        style_cell(c, font=name_font, fill=name_fill, alignment=left_center)

def fill_cells(ws, schedule):
    for r, person in enumerate(staff, start=DATA_START_ROW):
        for day in range(1, num_days + 1):
            c = ws.cell(row=r, column=day + 1)
            c.value = schedule[person][day]
            style_cell(c, alignment=center)
            if schedule[person][day] == "D":
                c.fill = d_fill
                c.font = d_font
            elif schedule[person][day] == "N":
                c.fill = n_fill
                c.font = n_font
            elif schedule[person][day] == "U":
                c.fill = u_fill
                c.font = u_font
            else:
                c.font = w_font