import openpyxl, json

SRC = '/sessions/peaceful-affectionate-goodall/mnt/uploads/CONTRATACION SP-5.xlsx'
wb = openpyxl.load_workbook(SRC, data_only=True)
GREEN = {'FF00FF00'}

def is_green(cell):
    try:
        fg = cell.fill.fgColor.rgb
    except Exception:
        return False
    return isinstance(fg, str) and fg in GREEN

# ---- RESUMEN ----
ws = wb['RESUMEN']
resumen = {}
for r in range(2, 14):
    programa = ws.cell(row=r, column=1).value
    if not programa or programa == 'TOTAL':
        continue
    abogado = ws.cell(row=r, column=7).value
    cdp = {}
    for mes, col in [('JULIO', 4), ('AGOSTO', 5), ('SEPTIEMBRE', 6)]:
        val = ws.cell(row=r, column=col).value
        cell = ws.cell(row=r, column=col)
        cdp[mes] = 'na' if not val else ('solicitado' if is_green(cell) else 'pendiente')
    resumen[programa] = {'abogado': abogado, 'cdp': cdp}

SHEET_TO_PROGRAMA = {
    'ZOO': 'ZOONOSIS', 'PAI': 'PAI', 'PIC': 'PIC', 'REFERENTES': 'REFERENTES',
    'VIGILANCIA': 'VIGILANCIA', 'AMBIE-MEDICA': 'AMBIENTE', 'LSP': 'LSP', 'TB': 'TUBERCULOSIS',
    'AUTOSAN': 'AUTORIDAD SANITARIA', 'FRE': 'FRE', 'ETV': 'ETV',
}

def norm_mes(v):
    if v is None:
        return None
    s = str(v).strip().upper()
    if not s or s == 'NA':
        return None
    fixes = {'SEPTIEM': 'SEPTIEMBRE', 'SEPTIEMBR': 'SEPTIEMBRE'}
    s = fixes.get(s, s)
    if 'JULIO' in s and 'DECIEMBRE' in s.replace('DICIEMBRE','DECIEMBRE'):
        return 'JULIO'  # 'EMPIEZAN 15 DE JULIO A 15 DE DECIEMBRE' -> starts julio
    return s

def clean(v):
    if isinstance(v, str):
        v = v.strip()
        return v if v else None
    return v

records = []
uid = 1
for sheet, programa in SHEET_TO_PROGRAMA.items():
    ws = wb[sheet]
    for r in range(2, ws.max_row + 1):
        contratista = clean(ws.cell(row=r, column=6).value)
        if not contratista or contratista.strip().upper() == 'NA':
            continue
        perfil = clean(ws.cell(row=r, column=5).value)
        objeto = clean(ws.cell(row=r, column=7).value)
        h = ws.cell(row=r, column=8).value   # PRODUC 2 SEM
        i = ws.cell(row=r, column=9).value   # VALOR POR PRODUCTO
        j = ws.cell(row=r, column=10).value  # VALOR CDP
        fuente = clean(ws.cell(row=r, column=11).value)
        inicia1 = clean(ws.cell(row=r, column=12).value)
        termina_inicial = clean(ws.cell(row=r, column=13).value)
        adicion = clean(ws.cell(row=r, column=14).value)
        prod1 = ws.cell(row=r, column=15).value
        inicia2_raw = ws.cell(row=r, column=16).value
        finaliza2_raw = ws.cell(row=r, column=17).value
        total_prod = ws.cell(row=r, column=18).value

        inicia2 = norm_mes(inicia2_raw)
        finaliza2 = norm_mes(finaliza2_raw)

        prog_info = resumen.get(programa, {})
        abogado = prog_info.get('abogado')
        cdp_estado = None
        if inicia2 and prog_info.get('cdp', {}).get(inicia2):
            v = prog_info['cdp'][inicia2]
            cdp_estado = v if v != 'na' else None

        records.append({
            'id': uid,
            'programa': programa,
            'perfil': perfil,
            'contratista': contratista,
            'objeto': objeto,
            'productos_2sem': h,
            'valor_producto': i,
            'valor_cdp': j,
            'fuente': fuente,
            'inicia_1sem': inicia1,
            'termina_inicial': termina_inicial,
            'adicion': adicion,
            'productos_1sem': prod1,
            'inicia_2sem': inicia2,
            'finaliza_2sem': finaliza2,
            'inicia_2sem_raw': clean(inicia2_raw),
            'finaliza_2sem_raw': clean(finaliza2_raw),
            'total_productos': total_prod,
            'abogado': abogado,
            'cdp_estado': cdp_estado,
        })
        uid += 1

print('TOTAL RECORDS', len(records))
from collections import Counter
print(Counter(r['programa'] for r in records))

with open('/sessions/peaceful-affectionate-goodall/mnt/outputs/data.json', 'w', encoding='utf-8') as f:
    json.dump({'resumen': resumen, 'contratistas': records}, f, ensure_ascii=False, indent=2)
