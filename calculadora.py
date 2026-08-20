CUPOM_FRETE_GRATIS = "FRETEGRATIS"

LIMITE_FRETE_GRATIS = 50.00


def calcular_total(itens, desconto_percentual=0, entrega_express=0.0, cupom=None):

    if not 0 <= desconto_percentual <= 100:
        raise ValueError("O desconto precisa estar entre 0 e 100.")

    if entrega_express < 0:
        raise ValueError("A entrega express nao pode ser negativa.")

    subtotal = sum(
        preco_unitario * quantidade
        for preco_unitario, quantidade in itens
    )

    total_itens = round(subtotal * (1 - desconto_percentual / 100), 2)

    valor_entrega = entrega_express

    if cupom is not None:
        cupom_normalizado = cupom.strip().upper()

        if cupom_normalizado == CUPOM_FRETE_GRATIS:

            if total_itens > LIMITE_FRETE_GRATIS:
                valor_entrega = 0.0
        else:
            raise ValueError(f"Cupom invalido: {cupom}")

    total = total_itens + valor_entrega

    return round(total, 2)
