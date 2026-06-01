def analyze_contract_with_ai(text):

    risks = []

    risk_keywords = [
        "penalización",
        "demanda",
        "multa",
        "cancelación",
        "incumplimiento",
        "deuda",
        "fraude"
    ]

    for keyword in risk_keywords:

        if keyword.lower() in text.lower():

            risks.append(keyword)



    risk_level = "Bajo"

    if len(risks) >= 3:

        risk_level = "Alto"

    elif len(risks) >= 1:

        risk_level = "Medio"



    contract_type = "General"

    if "arrendamiento" in text.lower():

        contract_type = "Arrendamiento"

    elif "servicio" in text.lower():

        contract_type = "Servicios"

    elif "trabajo" in text.lower():

        contract_type = "Laboral"



    return {
        "summary": text[:1000],
        "risks_detected": risks,
        "risk_level": risk_level,
        "contract_type": contract_type
    }