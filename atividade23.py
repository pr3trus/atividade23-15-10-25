# Solicite ao usuário que escolha um método de pagamento: "pix", "cartão" ou "dinheiro". Mostre uma mensagem diferente para cada opção, como “Pagamento instantâneo via Pix” ou “Pagamento processado no cartão.”
formas_de_pagamento = ["pix", "cartão", "dinheiro"]
forma_de_pagamento = input("Insira a forma de pagamento: ")
if forma_de_pagamento == "pix":
    print("Pagamento instantâneo via Pix.")

elif forma_de_pagamento == "cartão":
    print("Pagamento processado no cartão.")

elif forma_de_pagamento == "dinheiro":
    print("Pagamento aceito")

else:
    print("Forma de pagamento não aceita")
    