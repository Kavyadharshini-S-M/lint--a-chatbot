import ollama
import sys
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

MODEL_NAME = "decision-companion"
BASE_MODEL = "gemma3:1b" # Fallback if user hasn't created the custom model yet

def create_custom_model():
    """Attempts to create the custom model from the Modelfile."""
    import subprocess
    try:
        print(f"{Fore.CYAN}Creating/Updating custom model '{MODEL_NAME}' from Modelfile...{Style.RESET_ALL}")
        # Use CLI directly for reliability
        result = subprocess.run(["ollama", "create", MODEL_NAME, "-f", "Modelfile"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"{Fore.GREEN}Model '{MODEL_NAME}' created successfully!{Style.RESET_ALL}\n")
            return True
        else:
            print(f"{Fore.RED}Error creating model: {result.stderr}{Style.RESET_ALL}")
            return False
    except FileNotFoundError:
        print(f"{Fore.RED}Error: 'Modelfile' not found or 'ollama' is not in PATH.{Style.RESET_ALL}")
        return False
    except Exception as e:
        print(f"{Fore.RED}Error creating model: {e}{Style.RESET_ALL}")
        return False

def chat():
    """Runs the main chat loop."""
    print(f"{Fore.YELLOW}Welcome to Lint, your Daily Decision Companion.{Style.RESET_ALL}")
    print("I'm here to help you weigh options and find clarity. Type 'quit' to exit.\n")

    history = []

    while True:
        try:
            user_input = input(f"{Fore.BLUE}You: {Style.RESET_ALL}").strip()
            if not user_input:
                continue

            if user_input.lower() in ["quit", "exit", "bye"]:
                print(f"{Fore.YELLOW}Goodbye! Hope you found clarity today.{Style.RESET_ALL}")
                break

            # Add user message to history
            history.append({"role": "user", "content": user_input})

            # Stream response
            print(f"{Fore.GREEN}Companion: {Style.RESET_ALL}", end="", flush=True)
            
            full_response = ""
            try:
                # Use the custom model
                stream = ollama.chat(
                    model=MODEL_NAME,
                    messages=history,
                    stream=True
                )
                
                for chunk in stream:
                    content = chunk['message']['content']
                    print(content, end="", flush=True)
                    full_response += content
                
                print() # Newline after response
                
                # Add assistant response to history
                history.append({"role": "assistant", "content": full_response})
                
                # Keep history short-term (last 10 turns to save context window/memory)
                if len(history) > 20:
                    history = history[-20:]

            except ollama.ResponseError as e:
                print(f"\n{Fore.RED}Ollama Error: {e.error}{Style.RESET_ALL}")
                if e.status_code == 404:
                     print(f"{Fore.YELLOW}Tip: Make sure you've created the model by running the setup or ensuring Ollama is running.{Style.RESET_ALL}")

        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Goodbye!{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"\n{Fore.RED}An unexpected error occurred: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    # Check if we should try to create the model first
    if create_custom_model():
        chat()
    else:
        print("Falling back to base model for this session (behavior might not be customized).")
        MODEL_NAME = BASE_MODEL # Fallback
        chat()
