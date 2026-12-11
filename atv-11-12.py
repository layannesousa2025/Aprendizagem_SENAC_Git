def eh_bissexto(ano: int) -> bool:
    return ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0)


if __name__ == "__main__":
    ano = int(input("Digite um ano: "))

    if eh_bissexto(ano):
        print("O ano é bissexto!")
    else:
        print("O ano não é bissexto!")
