from collections import Counter
from openpyxl import Workbook
from openpyxl.cell import WriteOnlyCell
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from transformar import HEAD,convertir
from lectura import Incompatible

def append(ws,values,header=False):
    cells=[]
    for v in values:
        c=WriteOnlyCell(ws,value=v)
        if isinstance(v,str):
            if len(v)>32767: raise Incompatible("Texto superior al límite de Excel.")
            c.data_type="s"
        if header: c.font=Font(bold=True,color="174F63")
        cells.append(c)
    ws.append(cells)

def exportar(rep,out,rules,estimar=None):
    wb=Workbook(write_only=True)
    stats=Counter()
    try:
        clients,modes,qa=[wb.create_sheet(x) for x in ("Clientes","Modalidades","Control de calidad")]
        columnas = HEAD + ["Sexo estimado"] if estimar else HEAD
        for ws,head in ((clients,columnas),(modes,["ID de registro","Modalidad"]),(qa,["Control","Valor"])):
            ws.freeze_panes="A2"
            for i,k in enumerate(head,1): ws.column_dimensions[get_column_letter(i)].width=max(22,len(k)+3) if ws!=qa else 53
            append(ws,head,True)
        for record in rep.registros():
            stats["Registros de entrada"]+=1
            row,relations=convertir(rep,record,rules,stats)
            if estimar:
                row.append(estimar(row[4]))
            append(clients,row)
            stats["Clientes de salida"]+=1
            for mod in relations:
                append(modes,[row[0],mod])
                stats["Relaciones de salida"]+=1
        if not stats["Registros de entrada"]: raise Incompatible("Sin registros.")
        clients.auto_filter.ref=f"A1:{get_column_letter(len(columnas))}{stats['Clientes de salida']+1}"
        modes.auto_filter.ref=f"A1:B{stats['Relaciones de salida']+1}"
        append(qa,["Grupo etario",rep.group])
        append(qa,["Combinaciones en el original",rep.merges])
        for k,v in stats.items(): append(qa,[k,v])
        append(qa,["Diferencia de registros",stats["Registros de entrada"]-stats["Clientes de salida"]])
        append(qa,["Diferencia de modalidades",stats["Modalidades de entrada"]-stats["Modalidades repetidas"]-stats["Relaciones de salida"]])
        for k in rep.ind:
            for v,state in rules[k].items(): append(qa,[k+" · "+v,state])
        append(qa,["Agregación","Una condición positiva basta. Normal con solo normales, No aplica o vacíos da No. Todos No aplica o vacíos dan No determinable; categorías no reconocidas sin positivo también, con conteos separados."])
        wb.save(out)
        return stats
    finally:
        for ws in wb.worksheets:
            if ws._writer and ws._writer.out:
                from pathlib import Path
                if Path(ws._writer.out).exists():
                    ws.close()
                    ws._writer.cleanup()
