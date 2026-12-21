"""Triagem offline de uma amostra de um dia, em horário local."""
import csv
from pathlib import Path
from datetime import datetime, timedelta

BASE = Path(__file__).resolve().parent


def analisar(linhas):
    eventos, ids, alertas = [], set(), []
    for r in linhas:
        if (not all(r.get(k) for k in ('id','hora','origem','conta','resultado'))
                or r['id'] in ids or r['resultado'] not in ('falha','sucesso')):
            raise ValueError('Verifique campos ausentes, ID repetido ou resultado inválido')
        ids.add(r['id'])
        eventos.append((datetime.strptime(r['hora'], '%H:%M:%S'), r))
    janelas = {}
    for t, r in sorted(eventos, key=lambda x: x[0]):
        p, c = r['origem'], r['conta']
        janela = [(h,e) for h,e in janelas.get(p, []) if t-h <= timedelta(minutes=5)]
        anteriores = [e for h,e in janela if e['conta']==c]
        def incluir(tipo, grupo):
            alertas.append((r['hora'], p, tipo, ', '.join(e['id'] for e in grupo+[r])))
        if r['resultado']=='sucesso':
            if len(anteriores)>=3:
                incluir('Sucesso após falhas', anteriores)
            janela = [(h,e) for h,e in janela if e['conta']!=c]
        else:
            if len(anteriores)==2:
                incluir('Falhas repetidas', anteriores)
            contas = {e['conta'] for h,e in janela}
            if len(contas)==2 and c not in contas:
                incluir('Várias contas', [e for h,e in janela])
            janela.append((t,r))
        janelas[p] = janela
    return alertas


if __name__ == '__main__':
    with (BASE/'eventos.csv').open(encoding='utf-8', newline='') as f:
        linhas = list(csv.DictReader(f))
    alertas = analisar(linhas)
    with (BASE/'alertas.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['hora','origem','sinal','eventos'])
        writer.writerows(alertas)
    print(f'{len(linhas)} eventos, {len(alertas)} alertas')
    for a in alertas:
        print(' | '.join(a))
