import openpyxl, json, re

SRC = '/sessions/peaceful-affectionate-goodall/mnt/uploads/CONTRATACION SP-5.xlsx'
wb = openpyxl.load_workbook(SRC, data_only=True)

GREEN = {'FF00FF00'}  # bright green fill used for "CDP solicitado"

def is_green(cell):
    try:
        fg = cell.fill.fgColor.rgb
    except Exception:
        return False
    return isinstance(fg, str) and fg in GREEN

# ---------- RESUMEN sheet: program summary + CDP status by month + abogado ----------
ws = wb['RESUMEN']
resumen = {}
for r in range(2, 14):  # rows 2..13 are the 11 programs (14 is TOTAL)
    programa = ws.cell(row=r, column=1).value
    if not programa or programa == 'TOTAL':
        continue
    bpin = ws.cell(row=r, column=2).value
    total = ws.cell(row=r, column=3).value
    julio = ws.cell(row=r, column=4).value
    agosto = ws.cell(row=r, column=5).value
    sept = ws.cell(row=r, column=6).value
    abogado = ws.cell(row=r, column=7).value
    cdp = {}
    for mes, col in [('JULIO', 4), ('AGOSTO', 5), ('SEPTIEMBRE', 6)]:
        val = ws.cell(row=r, column=col).value
        cell = ws.cell(row=r, column=col)
        if not val:
            cdp[mes] = 'na'  # no contracts starting that month
        else:
            cdp[mes] = 'solicitado' if is_green(cell) else 'pendiente'
    resumen[programa] = {
        'bpin': bpin, 'total': total, 'julio': julio, 'agosto': agosto,
        'septiembre': sept, 'abogado': abogado, 'cdp': cdp,
    }

print(json.dumps(resumen, ensure_ascii=False, indent=2))
