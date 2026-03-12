from openpyxl import Workbook
from grafik import build_header, fill_schedule, build_summary_headers, build_summary_rows, build_daily_totals, set_dimensions
from scheduler import init_schedule, build_schedule, pre_assign_preferred

wb = Workbook()
ws = wb.active
ws.title = "Grafik"

schedule, state = init_schedule()
pre_assign_preferred(schedule, state)
build_schedule(schedule, state)
build_header(ws)
fill_schedule(ws, schedule)
build_summary_headers(ws)
build_summary_rows(ws)
build_daily_totals(ws)
set_dimensions(ws)

wb.save("grafik_kwiecien_2026.xlsx")
print("Grafik został wygenerowany i zapisany jako 'grafik_kwiecien_2026.xlsx'.")