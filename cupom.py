def aplicar_cupom(codigo_cupom: str, valor_compra: float) -> float:
    cupom = codigo_cupom.lower()
    
    if cupom == "cupom10":
        return 0.10
    elif cupom == "cupom25" and valor_compra > 100:
        return 0.25
    elif cupom == "descontovip" and valor_compra > 500:
        return 0.35
    else:
        return 0.0