from controller.clinica_controller import ClinicaController


def main():
    try:
        controller = ClinicaController()
        controller.executar()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrompido pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro fatal: {str(e)}")


if __name__ == "__main__":
    main()
