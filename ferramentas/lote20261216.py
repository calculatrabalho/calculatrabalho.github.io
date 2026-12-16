import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/calculatrabalho.github.io/midia/2026-12-16"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
PT="Portaria MTE 2.041/2026"
V={
"V-20261216-01_fiscalizacao_orienta_90_dias":[
 ("v","90 dias",MINT,"de orientação antes da multa","Nos primeiros 90 dias, o fiscal orienta e dá prazo antes de multar.",PT+", art. 17",4.4),
 ("c","16/12",OURO,"a contagem começa hoje","Para os 2 repousos e o limite de 42 horas, os 90 dias contam de 16/12/2026.",PT+", art. 17, I",4.6),
 ("c","Já vale",VERDE,"o seu direito","A dupla visita não suspende o direito: folgas e horas devidas desde 16/12/2026 podem ser cobradas.","MTE, Perguntas frequentes (25/11/2026)",4.8),
 ("c","Exceção",VERM,"sem orientação prévia","Falta de registro, fraude e embaraço à fiscalização ficam de fora desse critério.","MTE, Perguntas frequentes (25/11/2026)",4.6),
 ("v",None,None,"Calcule o seu grátis","Veja quanto vale a sua hora. Use a calculadora.",CTA,3.8)],
"V-20261216-02_banco_de_horas_corte_15_12":[
 ("v","15/12",MINT,"o corte do banco de horas","O saldo até 15/12/2026 é folgado ou pago como o acordo previa.",PT+", art. 13, § 5º",4.4),
 ("c","16/12",OURO,"novas horas, novas regras","As horas trabalhadas a partir de 16/12/2026 seguem os novos limites.",PT+", art. 13, § 5º",4.4),
 ("c","20h",VERDE,"no banco em 15/12","Quem tinha 20 horas positivas folga ou recebe essas 20h pelas condições do acordo.","MTE, Escala 5x2: perguntas frequentes",4.8),
 ("c","42h",VERM,"é o limite agora","Cláusula que passa de 42h por semana, ou dá menos de 2 repousos, perde o efeito.",PT+", art. 13, § 1º",4.8),
 ("v",None,None,"Calcule o seu grátis","Veja quanto vale a sua hora. Use a calculadora.",CTA,3.8)],
"V-20261216-03_jornada_menor_que_42h":[
 ("v","42h",MINT,"já trabalha menos?","O novo limite não obriga a reduzir proporcionalmente jornadas que já são menores.","STF, notícia de 15/12/2026",4.8),
 ("c","R$ 0",OURO,"de corte no salário","A redução da jornada não pode diminuir o salário nem os pisos.",PT+", art. 6º",4.4),
 ("c","40h",VERDE,"só em 16/12/2027","Sem acordo coletivo, as 40 horas não chegam antes: o regime definitivo é de 16/12/2027.","STF, notícia de 15/12/2026",4.8),
 ("c","STF",OURO,"manteve 16/12","O Plenário formou maioria para manter 16/12/2026 como início da jornada 5x2.","STF, notícia de 15/12/2026",4.6),
 ("v",None,None,"Calcule o seu grátis","Veja quanto vale a sua hora. Use a calculadora.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
C={
"C-20261216-01_sua_convencao_44h":[
 ("v",None,None,None,"Sua convenção coletiva prevê 44h ou 6 dias?","Veja o que perde o efeito hoje.","Arraste para o lado →"),
 ("c","PERDE O EFEITO",VERM,None,"Só a cláusula incompatível","Jornada acima do limite da fase (42h) ou menos de 2 repousos por semana deixa de valer a partir de 16/12/2026.","Portaria 2.041, art. 13, caput e § 1º"),
 ("c","CONTINUA VALENDO",VERDE,None,"O resto do acordo","As demais cláusulas e as mais favoráveis ao trabalhador seguem valendo.",PT+", art. 13, § 2º"),
 ("c","EXEMPLO DO MTE",OURO,None,"44h cai, piso fica","Convenção com 44h, piso de R$ 1.900 e vale-alimentação: a cláusula das 44h deixa de valer; piso e vale-alimentação continuam.","MTE, Perguntas frequentes (25/11/2026)"),
 ("c","RENEGOCIAR",VERDE,None,"Pode, dentro dos limites","As partes podem renegociar, respeitando os limites e as garantias da EC 141/2026. No voto do STF, o prazo é de 90 dias.","Portaria 2.041, art. 13, § 3º; STF 15/12"),
 ("v",None,None,None,"Calcule a sua hora","Calculadoras grátis:\ncalculatrabalho.github.io",CTA)],
}
for n,s in C.items(): carrossel(f"{P}/{n}",s); print(n,len(s),"telas")
slide(f"{P}/E-20261216-01_folgas_na_mesma_semana.png","v","16/12/2026",None,"2 folgas","podem ser seguidas ou não","Em regra, os 2 dias de repouso devem ser dados na mesma semana. Calcule o seu grátis: link na bio.","MTE (23/11/2026); Portaria 2.041, art. 4º")
slide(f"{P}/E-20261216-02_horario_por_escrito.png","c","VOCÊ SABIA?",None,"Por escrito","mudança de horário deve ser avisada assim","Segundo o MTE, qualquer mudança de horário deve ser comunicada por escrito ao trabalhador. Calcule o seu grátis: link na bio.","MTE · Escala 5x2: perguntas frequentes")
