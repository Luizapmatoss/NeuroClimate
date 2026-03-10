from NeuroClimate.database import create_tables, create_session, save_trial, get_trials_by_session
from NeuroClimate.experiment import run_single_trial
from NeuroClimate.analysis import analyze_session
from NeuroClimate.nasa_api import get_environment_data
from NeuroClimate.database import get_all_sessions
from NeuroClimate.analysis import plot_reaction_times


def show_menu():
    print("\n===============================")
    print("🧠  COGNITIVE REACTION SYSTEM")
    print("===============================")
    print("1 - Iniciar novo experimento")
    print("2 - Ver histórico de sessões")
    print("3 - Sair")
    print("===============================\n")


def run_experiment():

    print("\n=== Configuração do Experimento ===\n")

    age = int(input("Digite sua idade: "))
    sleep_hours = float(input("Quantas horas você dormiu hoje? "))

    print("\nColetando dados ambientais da NASA...\n")

    temperature, humidity, radiation, wind, pressure = get_environment_data()

    print(f"\n📍 Cidade: Belo Horizonte - MG")
    print(f"🌡 Temperatura: {temperature}°C")
    print(f"💧 Umidade: {humidity}%")
    print(f"☀ Radiação solar: {radiation}")
    print(f"🌬 Vento: {wind} m/s")
    print(f"📉 Pressão atmosférica: {pressure} hPa")

    session_id = create_session(temperature, radiation, age, sleep_hours)

    print(f"\nSessão criada com ID: {session_id}")
    print("\nPrepare-se para o teste de tempo de reação!")
    print("Quando aparecer 'CLIQUE!', pressione ENTER o mais rápido possível.\n")

    for trial in range(1, 21):  # 20 tentativas
        reaction_time = run_single_trial(trial)

        print(f"Tempo de reação: {reaction_time:.2f} ms")

        save_trial(session_id, trial, reaction_time)

    print("\n>> Experimento finalizado!")

    trials = get_trials_by_session(session_id)
    results = analyze_session(trials)

    print("\n==============================")
    print("📊 RESULTADOS DA SESSÃO")
    print("==============================")
    print(f"Outliers removidos: {results['removed_outliers']}")
    print(f"Média: {results['mean']:.2f} ms")
    print(f"Desvio Padrão: {results['stdev']:.2f} ms")
    print(f"Variância: {results['variance']:.2f}")
    print(f"Mínimo: {results['min']:.2f} ms")
    print(f"Máximo: {results['max']:.2f} ms")
    print("==============================\n")
    
    plot_reaction_times(trials)
    
def show_sessions():
    
    sessions = get_all_sessions()
    
    print("\n=== HISTÓRICO DE EXPERIMENTOS ===\n")
    
    if not sessions:
        print("Nenhum experimento registrado\n")
        return
    
    for s in sessions:
        print(
            f"ID: {s[0]} | Data: {s[2]} | Idade: {s[2]} | Sono: {s[3]}h | Temp: {s[4]}°C"
        )


def main():

    create_tables()

    while True:

        show_menu()

        option = input("Escolha uma opção: ")

        if option == "1":
            run_experiment()
            
        elif option == "2":
            show_sessions()

        elif option == "3":
            print("\nEncerrando sistema... até a próxima! 👋\n")
            break

        else:
            print("\nOpção inválida.\n")


if __name__ == "__main__":
    main()