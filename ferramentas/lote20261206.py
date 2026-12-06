import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261206"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
STF="STF, ADIs 8041 e 8042 (liminar)"
V={
"V-20261206-01_sem_acordo_8h24":[("v","8h24",MINT,"Sem acordo na empresa?","O STF liberou até 8h24 por dia, em 5 dias, sem hora extra nos 24 minutos.",STF,3.8),
 ("c","42h",VERDE,"por semana","A partir de 16/12 valem 42 horas e 2 folgas remuneradas, com ou sem acordo coletivo.","EC 141/2026; STF, ADIs 8041 e 8042",4.6),
 ("c","24 min",OURO,"sem adicional","Só esses 24 minutos acima da 8ª hora ficam sem hora extra. O que passar disso continua sendo hora extra.","STF, ADIs 8041 e 8042 (liminar)",5.0),
 ("c","15/12/2027",VERM,"até quando vale","A regra vale na etapa de transição. Em 16/12/2027, o limite cai para 40 horas.","STF, ADIs 8041 e 8042; EC 141/2026",4.4),
 ("v",None,None,"Calcule o seu grátis","Liminar: o Plenário do STF ainda vai julgar o caso.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
