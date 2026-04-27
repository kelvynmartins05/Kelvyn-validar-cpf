import re

def validar_cpf(cpf: str) -> bool:
    # Remove caracteres não numéricos
    cpf = re.sub(r'[^0-9]', '', cpf)
    
    # Verifica se tem 11 dígitos
    if len(cpf) != 11:
        return False
        
    # Verifica se todos os dígitos são iguais (ex: 111.111.111-11 é inválido mas passaria na matemática)
    if cpf == cpf[0] * 11:
        return False

    # Cálculo do primeiro dígito verificador
    soma_1 = sum(int(cpf[i]) * peso for i, peso in enumerate(range(10, 1, -1)))
    digito_1 = (soma_1 * 10) % 11
    if digito_1 == 10:
        digito_1 = 0
        
    if digito_1 != int(cpf[9]):
        return False

    # Cálculo do segundo dígito verificador
    soma_2 = sum(int(cpf[i]) * peso for i, peso in enumerate(range(11, 1, -1)))
    digito_2 = (soma_2 * 10) % 11
    if digito_2 == 10:
        digito_2 = 0
        
    if digito_2 != int(cpf[10]):
        return False

    return True

# --- Interface do Aplicativo ---
if __name__ == "__main__":
    print("-" * 30)
    print("    VALIDADOR DE CPF")
    print("-" * 30)
    
    cpf_input = input("Digite o CPF (com ou sem pontuação): ")
    
    if validar_cpf(cpf_input):
        print("\n CPF válido!")
    else:
        print("\n CPF inválido!")
