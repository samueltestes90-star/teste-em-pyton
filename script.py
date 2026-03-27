def conversor_v2():
    print("--- Conversor de KM com Tempo em Dias ---")

    try:
        km = float(input("Digite a distância em quilômetros (km): "))

        # Conversões básicas
        print(f"\nDistância convertida:")
        print(f"- {km * 1000:,.2f} Metros")
        print(f"- {km * 0.621371:,.2f} Milhas")

        quer_tempo = input("\nDeseja calcular o tempo de viagem? (s/n): ").lower()

        if quer_tempo == 's':
            v_media = float(input("Digite a velocidade média (km/h): "))

            if v_media <= 0:
                print("A velocidade deve ser maior que zero!")
            else:
                total_horas = km / v_media

                # Cálculo de Dias, Horas e Minutos
                dias = int(total_horas // 24)
                horas = int(total_horas % 24)
                minutos = int((total_horas - int(total_horas)) * 60)

                # Exibição corrigida (sem quebra de linha no meio da string)
                resultado = "\nTempo estimado: "
                if dias > 0:
                    resultado += f"{dias} dia(s), "

                resultado += f"{horas}h e {minutos}min"

                print(resultado)

    except ValueError:
        print("Erro: Digite apenas números.")


if __name__ == "__main__":
    conversor_v2()
