import csv

class OrcamentoAluguel:
    def __init__(self):
        # Valores base
        self.VALOR_CONTRATO_TOTAL = 2000.00
        
    def calcular_aluguel(self, tipo_imovel, qtd_quartos, possui_garagem, qtd_vagas_estudio, tem_criancas):
        aluguel_base = 0.0
        adicionais = 0.0

        # 1. Regra do tipo de imóvel
        if tipo_imovel == 1:  # Apartamento
            aluguel_base = 700.00
            if qtd_quartos == 2:
                adicionais += 200.00
            if possui_garagem:
                adicionais += 300.00
            
            # Desconto de 5% para apartamentos sem crianças
            subtotal = aluguel_base + adicionais
            if not tem_criancas:
                subtotal *= 0.95
            return subtotal

        elif tipo_imovel == 2:  # Casa
            aluguel_base = 900.00
            if qtd_quartos == 2:
                adicionais += 250.00
            if possui_garagem:
                adicionais += 300.00
            return aluguel_base + adicionais

        elif tipo_imovel == 3:  # Estúdio
            aluguel_base = 1200.00
            if qtd_vagas_estudio > 0:
                if qtd_vagas_estudio <= 2:
                    adicionais += 250.00
                else:
                    adicionais += 250.00 + ((qtd_vagas_estudio - 2) * 60.00)
            return aluguel_base + adicionais

        return 0.0

    def gerar_csv_12_parcelas(self, valor_aluguel_mensal, parcelas_contrato, valor_parcela_contrato):
        nome_arquivo = "orcamento_12_meses.csv"
        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(["Mês", "Aluguel Mensal (R$)", "Parcela Contrato (R$)", "Total Mensal (R$)"])
            
            for mes in range(1, 13):
                p_contrato = valor_parcela_contrato if mes <= parcelas_contrato else 0.0
                total_mes = valor_aluguel_mensal + p_contrato
                writer.writerow([
                    f"Mês {mes}",
                    f"{valor_aluguel_mensal:.2f}",
                    f"{p_contrato:.2f}",
                    f"{total_mes:.2f}"
                ])
        print(f"\n[SUCESSO] Arquivo '{nome_arquivo}' gerado com sucesso!")

def executar_sistema():
    orcamento = OrcamentoAluguel()
    print("=" * 50)
    print("   SISTEMA DE ORÇAMENTO IMOBILIÁRIO - EMPRESA R.M")
    print("=" * 50)

    print("\nEscolha o tipo de imóvel:")
    print("1 - Apartamento (R$ 700,00 - 1 quarto)")
    print("2 - Casa (R$ 900,00 - 1 quarto)")
    print("3 - Estúdio (R$ 1.200,00)")
    
    tipo = int(input("Digite a opção (1-3): "))
    
    quartos = 1
    garagem = False
    vagas_estudio = 0
    tem_criancas = True

    if tipo in (1, 2):
        quartos = int(input("Quantidade de quartos (1 ou 2): "))
        garagem = input("Deseja incluir vaga de garagem? (S/N): ").strip().upper() == 'S'
        if tipo == 1:
            tem_criancas = input("O imóvel terá crianças residentes? (S/N): ").strip().upper() == 'S'
    elif tipo == 3:
        vagas_estudio = int(input("Quantidade de vagas de estacionamento desejadas (0 para nenhuma): "))

    # Cálculo do Aluguel
    aluguel_mensal = orcamento.calcular_aluguel(tipo, quartos, garagem, vagas_estudio, tem_criancas)

    # Condições do Contrato
    print("\n--- CONTRATO IMOBILIÁRIO (R$ 2.000,00) ---")
    parcelas_contrato = int(input("Em quantas vezes deseja parcelar o contrato? (1 a 5x): "))
    if parcelas_contrato < 1: parcelas_contrato = 1
    if parcelas_contrato > 5: parcelas_contrato = 5

    valor_parcela_contrato = orcamento.VALOR_CONTRATO_TOTAL / parcelas_contrato

    # Resumo Final
    print("\n" + "=" * 50)
    print("               RESUMO DO ORÇAMENTO")
    print("=" * 50)
    print(f"Valor do Aluguel Mensal: R$ {aluguel_mensal:.2f}")
    print(f"Contrato: {parcelas_contrato}x de R$ {valor_parcela_contrato:.2f}")
    print(f"Total nos primeiros {parcelas_contrato} meses: R$ {(aluguel_mensal + valor_parcela_contrato):.2f}/mês")
    print(f"Total do mês {parcelas_contrato + 1} em diante: R$ {aluguel_mensal:.2f}/mês")
    print("=" * 50)

    gerar = input("\nDeseja gerar o arquivo CSV com as 12 parcelas detalhadas? (S/N): ").strip().upper()
    if gerar == 'S':
        orcamento.gerar_csv_12_parcelas(aluguel_mensal, parcelas_contrato, valor_parcela_contrato)

if __name__ == "__main__":
    executar_sistema()
    