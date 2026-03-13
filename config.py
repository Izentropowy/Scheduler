import calendar
from openpyxl.styles import PatternFill, Alignment, Font, Border, Side
from datetime import date
import locale

locale.setlocale(locale.LC_TIME, "Polish_Poland.1250")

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


TITLE_ROW = 1
HEADER_ROW = 2
DAYS_ROW = 3
DATA_START_ROW = 4
FIRST_DAY_COL = 2

weekend_fill = PatternFill(start_color="F79646", end_color="F79646", fill_type="solid")
header_fill = PatternFill(start_color="A8D8F8", end_color="A8D8F8", fill_type="solid")
summary_fill = PatternFill(start_color="CFC0F0", end_color="CFC0F0", fill_type="solid")
name_fill = PatternFill(start_color="DDE8F8", end_color="DDE8F8", fill_type="solid")
total_fill = PatternFill(start_color="DEDEDE", end_color="DEDEDE", fill_type="solid")
summary_d_fill = PatternFill(start_color="39DF5D", end_color="39DF5D", fill_type="solid")
summary_n_fill = PatternFill(start_color="A8D8F8", end_color="A8D8F8", fill_type="solid")
d_fill = PatternFill(start_color="39DF5D", end_color="39DF5D", fill_type="solid")
n_fill = PatternFill(start_color="A8D8F8", end_color="A8D8F8", fill_type="solid")
u_fill = PatternFill(start_color="FCCFA0", end_color="FCCFA0", fill_type="solid")
title_fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")

header_font = Font(name="Arial", bold=True, size=9)
cell_font = Font(name="Arial", bold=True, size=9)
d_font = Font(name="Arial", size=9, bold=True, color="375623")
n_font = Font(name="Arial", size=9, bold=True, color="1F4E79")
u_font = Font(name="Arial", size=9, bold=True, color="843C0C")
w_font = Font(name="Arial", size=9, bold=True, color="AAAAAA")
name_font = Font(name="Arial", size=8, bold=True)
total_font = Font(name="Arial", size=7, bold=False)
title_font = Font(name="Arial", size=12, bold=True, color="FFFFFF")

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

