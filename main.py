# main.py
from chatbot import RuleBasedChatbot
import sys
import os

def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_welcome():
    """Print welcome message"""
    print("=" * 60)
    print("          Welcome to Simple Rule-Based Chatbot")
    print("=" * 60)
    print("\nCommands:")
    print("  /help     - Show this help message")
    print("  /history  - Show conversation history")
    print("  /reset    - Reset conversation context")
    print("  /clear    - Clear screen")
    print("  /quit     - Exit the chatbot")
    print("\n" + "=" * 60 + "\n")

def main():
    """Main interactive loop"""
    # Create chatbot instance
    bot_name = input("Enter chatbot name (default: ChatBot): ").strip()
    if not bot_name:
        bot_name = "ChatBot"
    
    chatbot = RuleBasedChatbot(bot_name)
    
    clear_screen()
    print_welcome()
    
    print(f"{bot_name}: Hello! I'm {bot_name}. How can I help you today?")
    print("-" * 60)
    
    # Log initial greeting
    chatbot.log_conversation("SYSTEM_START", f"{bot_name} started")
    
    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            # Check for commands
            if user_input.lower() == '/quit':
                print(f"\n{bot_name}: Goodbye! Have a great day!")
                chatbot.log_conversation(user_input, "Goodbye!")
                print("\nConversation saved to conversation.log")
                break
            
            elif user_input.lower() == '/help':
                print_welcome()
                continue
            
            elif user_input.lower() == '/history':
                print(chatbot.show_history())
                continue
            
            elif user_input.lower() == '/reset':
                print(f"\n{bot_name}: {chatbot.reset_context()}")
                continue
            
            elif user_input.lower() == '/clear':
                clear_screen()
                print_welcome()
                print(f"{bot_name}: Screen cleared! How can I help?")
                continue
            
            elif not user_input:
                print(f"{bot_name}: Please type something!")
                continue
            
            # Get bot response
            response = chatbot.get_response(user_input)
            print(f"\n{bot_name}: {response}")
            
        except KeyboardInterrupt:
            print(f"\n\n{bot_name}: Goodbye! Thanks for chatting!")
            break
        
        except Exception as e:
            print(f"\n{bot_name}: Sorry, an error occurred: {e}")
            chatbot.log_conversation("ERROR", str(e))

if __name__ == "__main__":
    # Create log file if it doesn't exist
    if not os.path.exists('conversation.log'):
        with open('conversation.log', 'w', encoding='utf-8') as f:
            f.write("=== Chatbot Conversation Log ===\n\n")
    
    main()