import requests
import json

API_URL = "http://localhost:8080/chat"


def main():
    """
    Inicia um simulador de chat interativo no terminal.
    """
    print("===================================================================")
    print("========= INICIANDO SIMULADOR DE CHAT VIA TERMINAL =========")
    print("===================================================================")
    
    session_id = "conversa-terminal-001"
    print(f"\nIniciando chat com a sessão: '{session_id}'.")
    print("Digite 'sair' a qualquer momento para terminar.")
    print("-------------------------------------------------------------------\n")


    while True:
        try:
            mensagem_cliente = input("VOCÊ: ")
            if mensagem_cliente.lower() in ["sair", "exit", "quit"]:
                print("\nEncerrando o simulador de chat.")
                break
            if not mensagem_cliente:
                continue
                
            print("\n>>>> AGUARDANDO RESPOSTA DO AGENTE...")
            
            payload = {"session_id": session_id, "mensagem": mensagem_cliente}
            response = requests.post(API_URL, json=payload, timeout=60) # Adicionado timeout
            response.raise_for_status()
            
            resposta_json = response.json()
            
            print("\n<<<< RESPOSTA RECEBIDA:")

            agent_name = resposta_json.get('agente', 'Agente Desconhecido')
            agent_output = resposta_json.get('output', 'Sem mensagem de saída.')
            
            # Exibe a resposta formatada para o usuário
            print(f"\n  -> {agent_name}: \"{agent_output}\"\n")
            
            # Exibe o contexto completo para depuração
            print("--------------------------------------------------")
            print("(Contexto completo da resposta:)")
            print(json.dumps(resposta_json, indent=2, ensure_ascii=False))
            print("--------------------------------------------------\n")

        except requests.exceptions.RequestException as e:
            print(f"\n!!!! ERRO: Não foi possível conectar à API em {API_URL}.")
            print(f"!!!! Detalhes: {e}\n")
        except json.JSONDecodeError:
            print("\n!!!! ERRO: A resposta da API não era um JSON válido.")
            print(f"!!!! Resposta recebida: {response.text}\n")
        except KeyboardInterrupt:
            print("\nEncerrando o simulador de chat.")
            break

if __name__ == "__main__":
    main()