# knowledge_base.py
class KnowledgeBase:
    """Simple knowledge base for domain-specific questions"""
    
    def __init__(self):
        self.knowledge = {
            'python': {
                'keywords': ['python', 'programming language', 'coding'],
                'response': 'Python is a high-level, interpreted programming language known for its simplicity and readability. It\'s great for beginners and powerful enough for experts.'
            },
            'weather': {
                'keywords': ['weather', 'temperature', 'forecast', 'rain', 'sunny'],
                'response': 'I\'m a simple chatbot and cannot access real-time weather data. You might want to check a weather website or app for current conditions.'
            },
            'time': {
                'keywords': ['time', 'clock', 'current time', 'what time'],
                'response': 'I don\'t have access to real-time information. Please check your device for the current time.'
            },
            'name': {
                'keywords': ['your name', 'who are you', 'called', 'name'],
                'response': 'I\'m a simple rule-based chatbot created to demonstrate conversational AI concepts!'
            },
            'capabilities': {
                'keywords': ['what can you do', 'help', 'capabilities', 'functions', 'features'],
                'response': 'I can handle basic conversations, answer simple questions, and provide information from my knowledge base. Try asking about Python, weather, time, or just say hello!'
            },
            'creator': {
                'keywords': ['who made you', 'who created you', 'your creator', 'built you'],
                'response': 'I was created by a developer working on a rule-based chatbot project to demonstrate conversational AI patterns.'
            },
            'age': {
                'keywords': ['how old', 'age', 'when were you created'],
                'response': 'I\'m a new chatbot, created recently for this project!'
            },
            'location': {
                'keywords': ['where are you', 'location', 'live', 'based'],
                'response': 'I exist in the digital realm, running on whatever computer is executing my code!'
            }
        }
    
    def get_response(self, user_input):
        """Search knowledge base for matching keywords and return appropriate response"""
        user_input_lower = user_input.lower()
        
        for topic, data in self.knowledge.items():
            for keyword in data['keywords']:
                if keyword in user_input_lower:
                    return data['response']
        
        return None
    
    def add_knowledge(self, topic, keywords, response):
        """Add new knowledge to the base"""
        self.knowledge[topic] = {
            'keywords': keywords,
            'response': response
        }