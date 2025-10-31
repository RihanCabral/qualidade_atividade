# Constantes de preço
SORVETE_COMUM_VALOR = 15
SORVETE_PREMIUM_VALOR = 20
CASQUINHA_VALOR = 2
COPINHO_VALOR = 1
COBERTURA_SIMPLES_VALOR = 1
COBERTURA_ESPECIAL_VALOR = 2

# Variáveis mais intuitivas
sorvete_comum = SORVETE_COMUM_VALOR
sorvete_premium = SORVETE_PREMIUM_VALOR
copinho = COPINHO_VALOR
casquinha = CASQUINHA_VALOR
cobertura_simples = COBERTURA_SIMPLES_VALOR
cobertura_especial = COBERTURA_ESPECIAL_VALOR

def escolher_tipo_sorvete():
    opcoes = {
        "1": sorvete_comum,
        "2": sorvete_premium
    }

    print("\nEscolha o tipo de sorvete:")
    print("1 - Comum (R$15)")
    print("2 - Premium (R$20)")
    escolha = input("→ ")

    return opcoes.get(escolha, sorvete_comum)

def escolher_recipiente():
    opcoes = {
        "1": copinho,
        "2": casquinha
    }

    print("\nEscolha o recipiente:")
    print("1 - Copinho (+R$1)")
    print("2 - Casquinha (+R$2)")
    escolha = input("→ ")

    return opcoes.get(escolha, copinho)

def escolher_cobertura():
    opcoes = {
        "1": cobertura_simples,
        "2": cobertura_especial
    }

    print("\nEscolha a cobertura:")
    print("1 - Simples (+R$1)")
    print("2 - Especial (+R$2)")
    escolha = input("→ ")

    return opcoes.get(escolha, 0)

def calcular_preco_total():
    preco = 0
    preco += escolher_tipo_sorvete()
    preco += escolher_recipiente()
    preco += escolher_cobertura()
    return preco 


def main():
    print("🍦 Bem-vindo à Sorveteria do Código Limpo! 🍦")
    total = calcular_preco_total()
    print(f"\nO valor total do seu sorvete é: R${total:.2f}")


if __name__ == "__main__":
    main()