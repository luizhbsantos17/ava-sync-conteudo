def _divisao_mod2(bits: str, gerador: str, r: int, verbose: bool) -> int:
    """Divide 'bits' por 'gerador' (módulo 2) e retorna o resto (inteiro)."""
    mask = 1 << r          # bit mais significativo do gerador (posição r)
    g    = int(gerador, 2)
    w    = len(gerador)

    if verbose:
        print(f"{'passo':>5} | {'entra':>5} | {'shift+bit':>{w}} | {'reg':>{w}} | ação")
        print("-" * 58)

    reg = 0
    for i, bit in enumerate(bits):
        reg_shifted = (reg << 1) | int(bit)     # desloca e insere o bit
        if reg_shifted & mask:                  # se o topo ficou 1 → XOR
            reg  = reg_shifted ^ g
            acao = f"XOR com {gerador}"
        else:
            reg  = reg_shifted
            acao = "sem XOR"

        if verbose:
            print(f"{i+1:>5} | {bit:>5} | {reg_shifted:0{w}b}       | {reg:0{w}b}     | {acao}")

    if verbose:
        print("-" * 58)
    return reg


def crc_transmissor(dados: str, gerador: str, verbose: bool = True) -> str:
    """Calcula o CRC e retorna o quadro (dados + CRC)."""
    r = len(gerador) - 1
    dados_zeros = dados + "0" * r

    if verbose:
        print("=" * 60)
        print("TRANSMISSOR")
        print("=" * 60)
        print(f"Dados originais : {dados}")
        print(f"Gerador G       : {gerador}")
        print(f"Grau de G (r)   : {r}")
        print(f"Dados + r zeros : {dados_zeros}\n")

    resto = _divisao_mod2(dados_zeros, gerador, r, verbose)

    crc    = format(resto, f"0{r}b")
    quadro = dados + crc

    if verbose:
        print(f"\nResto (CRC)     : {crc}")
        print(f"Quadro enviado  : {quadro}\n")
    return quadro


def crc_receptor(quadro: str, gerador: str, verbose: bool = True) -> bool:
    """Verifica o quadro; retorna True se não há erro detectável."""
    r = len(gerador) - 1

    if verbose:
        print("=" * 60)
        print("RECEPTOR")
        print("=" * 60)
        print(f"Quadro recebido : {quadro}")
        print(f"Gerador G       : {gerador}\n")

    resto = _divisao_mod2(quadro, gerador, r, verbose)

    if verbose:
        print(f"\nResto final     : {format(resto, f'0{r}b')}")
        if resto == 0:
            print("✓ Resto = 0  →  Nenhum erro detectado.")
        else:
            print("✗ Resto ≠ 0  →  Erro detectado!")
    return resto == 0


# --------------------------- execução ---------------------------
if __name__ == "__main__":
    dados   = "1101"
    gerador = "101"

    quadro = crc_transmissor(dados, gerador)
    crc_receptor(quadro, gerador)

    # Teste com erro: inverte o 3º bit do quadro recebido
    print("\n\n### Teste com erro no 3º bit do quadro ###")
    pos = 2
    quadro_err = quadro[:pos] + ("1" if quadro[pos] == "0" else "0") + quadro[pos+1:]
    crc_receptor(quadro_err, gerador)