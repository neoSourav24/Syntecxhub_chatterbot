# chatbot.py
import re
import datetime
from knowledge_base import KnowledgeBase

class RuleBasedChatbot:
    """Simple rule-based chatbot with pattern matching and intent recognition"""
    
    def __init__(self, name="ChatBot"):
        self.name = name
        self.knowledge_base = KnowledgeBase()
        self.conversation_history = []
        self.context = {}
        
        # Define intents and their patterns
        self.intents = {
            'greeting': {
                'patterns': [
                    r'hello', r'hi', r'hey', r'good morning', 
                    r'good afternoon', r'good evening', r'howdy'
                ],
                'responses': [
                    "Hello! How can I help you today?",
                    "Hi there! What can I do for you?",
                    "Hey! Nice to meet you. How can I assist?",
                    f"Hello! I'm {self.name}. How are you today?"
                ]
            },
            
            'goodbye': {
                'patterns': [
                    r'bye', r'goodbye', r'see you', r'take care', 
                    r'have a good day', r'farewell'
                ],
                'responses': [
                    "Goodbye! Have a great day!",
                    "See you later! Take care!",
                    "Bye! It was nice talking to you!"
                ]
            },
            
            'how_are_you': {
                'patterns': [
                    r'how are you', r'how do you do', r'how\'s it going',
                    r'how are things', r'you doing'
                ],
                'responses': [
                    "I'm doing great, thanks for asking! How about you?",
                    "I'm functioning well! How can I help you today?",
                    "All systems operational! Thanks for checking in."
                ]
            },
            
            'thanks': {
                'patterns': [
                    r'thanks', r'thank you', r'appreciate it', r'gracias'
                ],
                'responses': [
                    "You're welcome!",
                    "Happy to help!",
                    "My pleasure!",
                    "Anytime!"
                ]
            },
            
            'help': {
                'patterns': [
                    r'help', r'support', r'can you help', r'assistance',
                    r'what can you do', r'capabilities'
                ],
                'responses': [
                    "I can help with basic conversation, answer questions from my knowledge base, and provide information on various topics. Try asking me about Python, weather, time, or just chat with me!",
                    "I'm here to help! You can ask me questions, have small talk, or request information. What would you like to know?"
                ]
            },
            
            'name_query': {
                'patterns': [
                    r'your name', r'who are you', r'what are you called',
                    r'what\'s your name'
                ],
                'responses': [
                    f"My name is {self.name}! I'm a rule-based chatbot.",
                    f"I'm {self.name}, your virtual assistant!"
                ]
            },
            
            'user_name': {
                'patterns': [
                    r'my name is (\w+)', r'call me (\w+)', r'i am (\w+)',
                    r'i\'m (\w+)'
                ],
                'responses': [
                    "Nice to meet you, {name}!",
                    "Hello {name}! Great to meet you!",
                    "Hi {name}! How can I help you today?"
                ]
            },
            
            'joke': {
                'patterns': [
                    r'tell me a joke', r'joke', r'make me laugh', r'funny'
                ],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "What do you call a fake noodle? An impasta!",
                    "Why did the scarecrow win an award? Because he was outstanding in his field!",
                    "What do you call a bear with no teeth? A gummy bear!"
                ]
            },
            
            'feeling': {
                'patterns': [
                    r'i am (happy|sad|angry|tired|bored|excited|good|bad)',
                    r'i feel (happy|sad|angry|tired|bored|excited|good|bad)',
                    r'i\'m (happy|sad|angry|tired|bored|excited|good|bad)'
                ],
                'responses': [
                    "That's {feeling} to hear! How can I assist you?",
                    "I see you're feeling {feeling}. Is there anything specific you'd like to talk about?",
                    "Thanks for sharing that with me! How can I help?"
                ]
            }
        }
        
        # Small talk responses
        self.small_talk = {
            'weather': [
                "I wish I could tell you about the weather, but I'm just a text-based bot!",
                "I don't have access to weather data, sorry!",
                "You might want to check a weather app for that information."
            ],
            'favorite': [
                "I don't have favorites since I'm just a program!",
                "As a bot, I don't really have preferences.",
                "That's an interesting question! I'm not really capable of having favorites."
            ]
        }
    
    def log_conversation(self, user_input, bot_response):
        """Log conversation to file"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] User: {user_input}\n[{timestamp}] Bot: {bot_response}\n---\n"
        
        with open('conversation.log', 'a', encoding='utf-8') as log_file:
            log_file.write(log_entry)
        
        # Also store in memory
        self.conversation_history.append({
            'timestamp': timestamp,
            'user': user_input,
            'bot': bot_response
        })
    
    def match_intent(self, user_input):
        """Match user input against defined intents"""
        user_input_lower = user_input.lower()
        
        for intent_name, intent_data in self.intents.items():
            for pattern in intent_data['patterns']:
                # Check if pattern matches (using regex)
                match = re.search(pattern, user_input_lower)
                if match:
                    # Extract any groups (like name)
                    groups = match.groups()
                    
                    # Select random response
                    import random
                    response = random.choice(intent_data['responses'])
                    
                    # Format response with extracted groups if any
                    if groups and intent_name == 'user_name':
                        response = response.format(name=groups[0].capitalize())
                        self.context['user_name'] = groups[0].capitalize()
                    elif groups and intent_name == 'feeling':
                        response = response.format(feeling=groups[0])
                    
                    return response
        
        return None
    
    def get_response(self, user_input):
        """Main method to get bot response"""
        if not user_input.strip():
            return "Please say something!"
        
        # First, check intents
        intent_response = self.match_intent(user_input)
        if intent_response:
            self.log_conversation(user_input, intent_response)
            return intent_response
        
        # Check knowledge base
        knowledge_response = self.knowledge_base.get_response(user_input)
        if knowledge_response:
            self.log_conversation(user_input, knowledge_response)
            return knowledge_response
        
        # Check for small talk
        for topic, responses in self.small_talk.items():
            if topic in user_input.lower():
                import random
                response = random.choice(responses)
                self.log_conversation(user_input, response)
                return response
        
        # Default response
        default_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "Interesting! Tell me more.",
            "I don't have information about that. Is there something else I can help with?",
            "I'm still learning. Can you ask me something else?",
            "That's beyond my current knowledge. Would you like to know about Python or my capabilities instead?"
        ]
        
        import random
        response = random.choice(default_responses)
        self.log_conversation(user_input, response)
        return response
    
    def show_history(self):
        """Display conversation history"""
        if not self.conversation_history:
            return "No conversation history yet."
        
        history_text = "\n=== Conversation History ===\n"
        for entry in self.conversation_history:
            history_text += f"\n[{entry['timestamp']}]"
            history_text += f"\nYou: {entry['user']}"
            history_text += f"\n{self.name}: {entry['bot']}\n"
        
        return history_text
    
    def reset_context(self):
        """Reset conversation context"""
        self.context = {}
        return "Context reset. Starting fresh!"