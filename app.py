from flask import Flask, render_template, request
import calendar
import datetime

app = Flask(__name__)

meses_pt = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]

dias_pt = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]

@app.route("/", methods=["GET", "POST"])
def calendario():
    hoje = datetime.date.today()

    mes = request.form.get("mes", hoje.month, type=int)
    ano = request.form.get("ano", hoje.year, type=int)

    cal = calendar.monthcalendar(ano, mes)

    nome_mes = meses_pt[mes - 1]

    return render_template(
        "index.html",
        calendario=cal,
        mes=nome_mes,
        ano=ano,
        meses=meses_pt,
        mes_atual=mes,
        dias=dias_pt
    )

if __name__ == "__main__":
    app.run(debug=True)


    

    