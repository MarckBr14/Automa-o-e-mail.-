def lembrete_funcionario(nome, destinatario, funcionarios, pendencias):
    return f"""

<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aviso</title>
</head>
<body>
    <p><strong>Olá {nome}, tudo bem?</p></strong>
    <p>Identificamos pendências em seu ponto eletrônico. Verifique em seu SAP (ausências não justificadas, pares incompletos, horas extras sem justificativa) e regularize de imediato:</p>
    <ul>
        <li>Justificar horas extras (Atividades Pontuais ou Serviços Inadiáveis);</li>
        <li>Incluir marcações manuais e/ou ajustar pares incompletos;</li>
        <li>Justificar ausências (quando não for compensação);</li>
        <li>Horas negativas para compensação, não há necessidade de justificar;</li>
    </ul>
    <p><strong>✅ Após ajustar, procure seu gestor para aprovação dos horários e justificativas.</strong><br>
    Qualquer gestor da mesma hierarquia pode aprovar.</p>
    <p><strong>🔔 Importante:</strong></p>
    <ul>
        <li>Não deixe para o último dia! O sistema processa lançamentos em 1 dia útil.</li>
        <li>O prazo para ajustes do SAP é sempre até o 3º dia útil do próximo mês</li>
    </ul>
    <p><strong>📞 Em caso de dúvidas, consulte o normativo disponível na intranet ou entre em contato com o Alô RH: 4004-3951 ou 0800 728 3951</strong><br>
    <p><strong>8300/ Diretoria de Recursos Humanos e Universeg<br>
    administrativorh@bradescoseguros.com.br<br>
    Bradesco Seguros S.A</strong></p>

"""

def lembrete_gestor(nome, destinatario, funcionario, pendencias):
    return f"""

    <!DOCTYPE html>
<html lang="pt-BR">
<head>
  
    </style>
</head>
<body>

    <p>Prezada(o) <strong>{nome}</strong>,</p>

  

    <p class="alerta">⚠️ Foram identificadas <strong>{pendencias} pendências</strong> de {funcionario} funcionários até o momento.</p>

    <p>A gestão do ponto é <strong>compartilhada entre funcionário e gestor</strong>, e o <strong>acompanhamento diário é recomendado pela Norma</strong>. Cada atualização leva 1 dia para refletir no sistema, por isso é essencial manter o ponto atualizado todos os dias.</p>

    <p class="checklist">✅ <strong>O que você precisa fazer agora:</strong></p>
    <ul>
        <p><strong>1. Acesse o Portal SAP:</strong></p>
        <ol>
            <p>Minha Equipe &gt; Posição Consolidada</p>
        </ol>
        <p><strong>2. Selecione o mês e a estrutura</strong> (até ver os números em azul).</p>
       
        <p><strong>3. Verifique as pendências indicadas nas colunas</strong>, e pela linha de total selecione os casos e aprove/reprove os lançamentos <strong>de forma massiva.</strong></p>
        <p><strong>4. Avalie e Aprove:</strong>
            <ul>
                <li>Horas lançadas manualmente</li>
                <li>Justificativas de Horas Extras</li>
                <li>Justificativa de Ausência: Trabalho remoto</li>
                <li>Demais Justificativas de Ausência</li>
            </ul>
        </p>
        <p><strong>5. Avalie HORAS NEGATIVAS:</strong>
            <ul>
                <li><strong>Compensação de horas extras</strong> → não justificar, manter com a sinalização em vermelho</li>
                <li><strong>Dia inteiro de compensação</strong> → Incluir justificativa “Folga Compensada”</li>
                <li><strong>Abono</strong> → incluir justificativa</li>
            </ul>
        </p>
        <p>6. Se tiver pendências de inclusão de justificativa ou marcação,<strong>você mesmo(a) pode lançar pontualmente para agilizar o processo.</strong></p>
    </ul>  
    
    <p>Para mais informações, consulte o Normativo “Jornada de Trabalho” disponível na intranet para mais detalhes.</p>

<p style="color: #b01030; font-weight: bold;">
    Para garantir um atendimento adequado e ágil, solicitamos que todas as respostas sejam centralizadas nesta caixa de e-mail corporativa.
   
    <p><strong>8300/ Diretoria de Recursos Humanos e Universeg<br>
    Bradesco Seguros S.A</strong></p>

   


    <h5>Classificação: ( x ) INTERNA &nbsp;&nbsp;&nbsp; ( &nbsp;&nbsp; ) CONFIDENCIAL &nbsp;&nbsp;&nbsp; ( &nbsp;&nbsp; ) PÚBLICA</h5>

    <h5>“O acesso ao conteúdo desta mensagem está autorizado, exclusivamente, para os destinatários nela contidos. A necessidade de reprodução desta mensagem a pessoas não enquadradas deve ser autorizada pelo Gestor da Informação, para identificá-lo contate o remetente."</h5>

</body>
</html>
"""

def msg(nome, destinatario, funcionario, pendencias):
    return f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
</style>
</head>
<body>
    <p><strong>O PONTO DA SUA EQUIPE CONTINUA COM PENDÊNCIA.</strong> Foram identificadas {pendencias} inconsistência(s) de {funcionario} funcionário(s).
    </ul>
    <p>Prezado(a) {nome},</p>

    <p>Com base nas atualizações feitas até ontem identificamos que {funcionario} funcionário(s) de sua equipe apresentam <strong>inconsistências de ponto eletrônico</strong>. O prazo de regularização se encerrou, e por isso precisa ser feito <strong>IMEDIATAMENTE</strong> para evitar descontos indevidos aos funcionários.</p>

    <p><strong>Atualizações realizadas na data de hoje serão processadas e verificadas apenas amanhã em sistema</strong>. Caso tenha feito as devidas aprovações hoje, pode desconsiderar este e-mail, apenas certifique-se de ter cumprido todas as etapas abaixo para não receber novas cobranças.</p>

    <p><strong>OBS:</strong> Caso já tenha entrado em contato com o Gertempos, aguardar o retorno dentro dos 5 dias úteis. Ou, se a pendência ainda permanece aberta, acompanhar informações no SAP.</p>

    <h3>O que precisa ser feito?</h3>
    <p>Verifique no painel de gestor (posição consolidada) se existem pendências de inclusão ou aprovação de marcações manuais e/ou justificativas. Lembrando que as justificativas incluídas pelo time devem ser avaliadas e aprovadas pelo gestor.</p>

    <ul>
        <li><strong>1. Aprovação de horas lançadas:</strong><li>
        Caminho: SAP &gt; Posição Consolidada &gt; selecionar Unidade &gt; Mês referência &gt; Pend. Aprov (última coluna)</p>

        <li><strong>2. Aprovação de justificativas exemplos ‘Trabalho Remoto’:</strong></li>
        Caminho: SAP &gt; Posição Consolidada &gt; selecionar Unidade &gt; Mês referência &gt; Coluna Ausências &gt; Pend. Vali Just</p>

        <li><strong>3. Folga Aniversário</strong>: O gestor deve incluir <strong>“AUSÊNCIA JUSTIFICADA”</strong></li></p>

        <li><strong>4. Falta:</strong> Registrar como <strong>'AUSÊNCIA NÃO JUSTIFICADA'</strong> e gravar, mesmo que já esteja visível.</li></p>

        <li><strong>5. Compensação de horas extras:</strong><br>
        Dia inteiro: registrar como “Folga compensada”<br>
        Horas parciais: não justificar, deixar como “Horas negativas”</li></p>

        <li><strong>6. Afastados por motivo de saúde:</strong> Registrar no SAP, aba <strong>'Inclusão de Licenças'</strong> (este procedimento tem que ser feito no dia do afastamento). Lembramos que <strong>"Ausência Justificada"</strong> não deve ser utilizada para incluir período de Licença Médica.</li></p>

        <li><strong>7. Ausências legais:</strong> Registrar conforme convenção coletiva (casamento, falecimento, etc.)</li>
    </ul>

    <p><strong>Lembrando!!!!</strong> Atualizações realizadas na data de hoje serão processadas e verificadas apenas amanhã em sistema. Caso tenha feito as devidas aprovações hoje, pode desconsiderar este e-mail, apenas certifique-se de ter cumprido todas as etapas acima para não receber novas cobranças.</p>

    <p>8300/ Diretoria de Recursos Humanos e Universeg<br>
     administrativorh@bradescoseguros.com.br</a><br>
    Bradesco Seguros S.A</p>
</body>
</html>
"""