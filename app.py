import csv
from flask import Flask, render_template, request, Response

app = Flask(__name__)

class OrcamentoAluguel:
    """Classe responsável por conter toda a regra de negócio do orçamento imobiliário."""
    def __init__(self):
        self.VALOR_CONTRATO_TOTAL = 2000.00

    def calcular_aluguel(self, tipo_imovel, quartos, garagem, vagas_estudio, tem_criancas):
        aluguel_base = 0.0
        adicionais = 0.0

        # 1. Apartamento
        if tipo_imovel == 'apartamento':
            aluguel_base = 700.00
            if quartos == 2:
                adicionais += 200.00
            if garagem:
                adicionais += 300.00
            
            subtotal = aluguel_base + adicionais
            # Desconto de 5% para apartamentos sem crianças
            if not tem_criancas:
                subtotal *= 0.95
            return subtotal

        # 2. Casa
        elif tipo_imovel == 'casa':
            aluguel_base = 900.00
            if quartos == 2:
                adicionais += 250.00
            if garagem:
                adicionais += 300.00
            return aluguel_base + adicionais

        # 3. Estúdio
        elif tipo_imovel == 'estudio':
            aluguel_base = 1200.00
            if vagas_estudio > 0:
                if vagas_estudio <= 2:
                    adicionais += 250.00
                else:
                    adicionais += 250.00 + ((vagas_estudio - 2) * 60.00)
            return aluguel_base + adicionais

        return 0.0

    def gerar_linhas_csv(self, valor_aluguel_mensal, parcelas_contrato):
        valor_parcela_contrato = self.VALOR_CONTRATO_TOTAL / parcelas_contrato
        linhas = [["Mes", "Aluguel Mensal (R$)", "Parcela Contrato (R$)", "Total Mensal (R$)"]]
        
        for mes in range(1, 13):
            p_contrato = valor_parcela_contrato if mes <= parcelas_contrato else 0.0
            total_mes = valor_aluguel_mensal + p_contrato
            linhas.append([
                f"Mes {mes}",
                f"{valor_aluguel_mensal:.2f}",
                f"{p_contrato:.2f}",
                f"{total_mes:.2f}"
            ])
        return linhas


@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    if request.method == 'POST':
        tipo_imovel = request.form.get('tipo_imovel')
        quartos = int(request.form.get('quartos', 1))
        garagem = request.form.get('garagem') == 'sim'
        vagas_estudio = int(request.form.get('vagas_estudio', 0))
        tem_criancas = request.form.get('tem_criancas') == 'sim'
        parcelas_contrato = int(request.form.get('parcelas_contrato', 1))

        orcamento = OrcamentoAluguel()
        aluguel_mensal = orcamento.calcular_aluguel(tipo_imovel, quartos, garagem, vagas_estudio, tem_criancas)
        parcela_contrato = orcamento.VALOR_CONTRATO_TOTAL / parcelas_contrato

        resultado = {
            'aluguel_mensal': f"{aluguel_mensal:.2f}",
            'parcelas_contrato': parcelas_contrato,
            'valor_parcela_contrato': f"{parcela_contrato:.2f}",
            'total_primeiros_meses': f"{(aluguel_mensal + parcela_contrato):.2f}",
            'tipo_imovel': tipo_imovel,
            'quartos': quartos,
            'garagem': garagem,
            'vagas_estudio': vagas_estudio,
            'tem_criancas': tem_criancas
        }

    return render_template('index.html', resultado=resultado)


@app.route('/download_csv', methods=['POST'])
def download_csv():
    tipo_imovel = request.form.get('tipo_imovel')
    quartos = int(request.form.get('quartos', 1))
    garagem = request.form.get('garagem') == 'true'
    vagas_estudio = int(request.form.get('vagas_estudio', 0))
    tem_criancas = request.form.get('tem_criancas') == 'true'
    parcelas_contrato = int(request.form.get('parcelas_contrato', 1))

    orcamento = OrcamentoAluguel()
    aluguel_mensal = orcamento.calcular_aluguel(tipo_imovel, quartos, garagem, vagas_estudio, tem_criancas)
    linhas = orcamento.gerar_linhas_csv(aluguel_mensal, parcelas_contrato)

    def generate():
        for row in linhas:
            yield ';'.join(row) + '\n'

    return Response(
        generate(),
        mimetype='text/csv',
        headers={"Content-disposition": "attachment; filename=orcamento_12_meses.csv"}
    )


if __name__ == '__main__':
    app.run(debug=True)
    