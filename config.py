import calendar
from openpyxl.styles import PatternFill, Alignment, Font, Border, Side
from datetime import date
import locale

locale.setlocale(locale.LC_TIME, "pl_PL.UTF-8")

year = 2026
month = 4
month_name = date(year, month, 1).strftime("%B %Y").upper()
num_days = calendar.monthrange(year, month)[1]
weekday_names = ["Pn", "Wt", "Śr", "Cz", "Pt", "Sb", "Nd"]
summary_col = num_days + 2

thin = Side(style="thin", color="888888")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center")
left_center = Alignment(horizontal="left", vertical="center")
header_font = Font(name="Arial", bold=True, size=9)
cell_font = Font(name="Arial", size=9)

TITLE_ROW = 1
HEADER_ROW = 2
DAYS_ROW = 3
DATA_START_ROW = 4
FIRST_DAY_COL = 2

weekend_fill = PatternFill(start_color="F4B084", end_color="F4B084", fill_type="solid")
header_fill = PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid")
summary_fill = PatternFill(start_color="b8a6d5", end_color="b8a6d5", fill_type="solid")
name_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
total_fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
summary_d_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
summary_n_fill = PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid")
d_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
n_fill = PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid")
u_fill = PatternFill(start_color="F4B084", end_color="F4B084", fill_type="solid")

d_font = Font(name="Arial", size=9, bold=True, color="375623")
n_font = Font(name="Arial", size=9, bold=True, color="1F4E79")
u_font = Font(name="Arial", size=9, bold=True, color="843C0C")
w_font = Font(name="Arial", size=9, bold=True, color="AAAAAA")
name_font = Font(name="Arial", size=8, bold=True)
total_font = Font(name="Arial", size=7, bold=False)

staff = [
    "Kasia 1", "Kasia 2", "Aga", "Iwona", "Maria",
    "Magda", "Asia", "Ewa", "Lucyna"
]

# 0=Pn, 1=Wt, 2=Sr, 3=Cz, 4=Pt, 5=Sb, 6=Nd
required_staff = {
    0: {"D": 2, "N": 2},
    1: {"D": 2, "N": 2},
    2: {"D": 2, "N": 2},
    3: {"D": 2, "N": 2},
    4: {"D": 2, "N": 1},
    5: {"D": 1, "N": 1},
    6: {"D": 1, "N": 1},
}

constraints = {
    "Maria": {"no_shifts": ["N"], "no_weekdays": [3, 5, 6]}  # 3=Cz, 5=Sb, 6=Nd
}

