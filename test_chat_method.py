import re
import random
from datetime import datetime

class NoAPIChatbot:
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! I'm your budget helper chatbot! How can I assist you today?",
                "Hi there! Ready to work on your financial goals? What would you like to start with?",
                "Hey! Great to see you. Let's talk about your budget and savings!"
            ],
            'farewell': [
                "Goodbye! Hope your budgeting goes well!",
                "See you later! Don't forget to track your expenses!",
                "Bye! Come back if you need more budget help!"
            ],
            'thanks': [
                "You're welcome! 😊 Happy to help with your finances!",
                "No problem! Let me know if you need more budget advice.",
                "Anytime! Remember, small consistent savings add up!"
            ],
            'budget_help': [
                "Let's create a budget! First, what's your monthly income?",
                "Budget planning time! Tell me about your income and major expenses.",
                "I can help with budgeting! Do you want to track expenses or create a savings plan?"
            ],
            'savings_help': [
                "Saving money is great! What percentage of your income do you want to save?",
                "Let's set savings goals! What are you saving for - emergency fund, vacation, or something else?",
                "Savings plan! A good start is the 50/30/20 rule: 50% needs, 30% wants, 20% savings."
            ],
            'expense_tracking': [
                "Expense tracking helps! Try categorizing: Housing, Food, Transport, Entertainment, etc.",
                "Let's track expenses! You can use a simple spreadsheet or budgeting app.",
                "Expense awareness is key! Review your bank statements to see where money goes."
            ],
            'project_help': [
                "I'd love to help with your project! What kind of project are you working on?",
                "Projects are exciting! Tell me more about what you're building.",
                "I can assist with project planning or ideas. What's your project about?"
            ],
            'memory_question': [
                "I remember our current conversation! We've been discussing: ",
                "Looking at what we've talked about so far: ",
                "Based on our chat: "
            ],
            'default': [
                "That's interesting! How does this relate to your budget or projects?",
                "I see. Would you like help with budgeting, savings, or something else?",
                "Thanks for sharing! How can I assist you with financial planning?",
                "I'm here to help with budgets and projects. What would you like to focus on?"
            ]
        }
        
        self.patterns = {
            'greeting': re.compile(r'\b(hello|hi|hey|hola|good morning|good afternoon)\b', re.IGNORECASE),
            'farewell': re.compile(r'\b(bye|goodbye|see ya|see you|good night)\b', re.IGNORECASE),
            'thanks': re.compile(r'\b(thanks|thank you|appreciate it|thx)\b', re.IGNORECASE),
            'budget_help': re.compile(r'\b(budget|money|finance|financial|income|expense)\b', re.IGNORECASE),
            'savings_help': re.compile(r'\b(save|saving|savings|invest|investment)\b', re.IGNORECASE),
            'expense_tracking': re.compile(r'\b(expense|spending|track|tracking|where.*money)\b', re.IGNORECASE),
            'project_help': re.compile(r'\b(project|assignment|homework|task|build|create)\b', re.IGNORECASE),
            'memory_question': re.compile(r'\b(remember|what did.*talk|previous|before|earlier)\b', re.IGNORECASE),
        }
        
        # Enhanced session memory
        self.conversation_history = []
        self.user_info = {
            'income': None,
            'savings_goal': None,
            'budget_categories': []
        }
    
    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        
        # Store in conversation history
        self.conversation_history.append({
            'timestamp': datetime.now().strftime("%H:%M:%S"),
            'user': user_input,
            'type': 'user'
        })
        
        # Check for empty input
        if not user_input:
            response = "Please type something so I can help with your budget!"
        else:
            # Pattern matching
            response = None
            for intent, pattern in self.patterns.items():
                if pattern.search(user_input):
                    if intent == 'memory_question':
                        # Add conversation summary to memory responses
                        base_response = random.choice(self.responses[intent])
                        summary = self.get_conversation_summary()
                        response = f"{base_response}\n{summary}"
                    else:
                        response = random.choice(self.responses[intent])
                    break
            
            # Default response if no pattern matched
            if not response:
                response = random.choice(self.responses['default'])
        
        # Store bot response
        self.conversation_history.append({
            'timestamp': datetime.now().strftime("%H:%M:%S"),
            'bot': response,
            'type': 'bot'
        })
        
        # Extract user info for personalization
        self._extract_user_info(user_input)
        
        return response
    
    def _extract_user_info(self, user_input):
        """Extract basic user information from conversation"""
        # Simple pattern matching for user data
        income_match = re.search(r'\$?(\d+,?\d+)\s*(dollars|usd|income|salary)', user_input, re.IGNORECASE)
        if income_match and not self.user_info['income']:
            self.user_info['income'] = income_match.group(1)
        
        savings_match = re.search(r'save\s*\$?(\d+,?\d+)', user_input, re.IGNORECASE)
        if savings_match and not self.user_info['savings_goal']:
            self.user_info['savings_goal'] = savings_match.group(1)
    
    def get_conversation_summary(self):
        """Get a summary of the current conversation"""
        if not self.conversation_history:
            return "We haven't discussed anything yet."
        
        user_messages = [msg['user'] for msg in self.conversation_history if msg['type'] == 'user']
        
        if len(user_messages) <= 3:
            recent_topics = user_messages
        else:
            recent_topics = user_messages[-3:]  # Last 3 user messages
        
        summary = "Recent topics:\n" + "\n".join([f"• '{topic}'" for topic in recent_topics])
        
        # Add user info if available
        if self.user_info['income']:
            summary += f"\n\nI remember you mentioned income: ${self.user_info['income']}"
        if self.user_info['savings_goal']:
            summary += f"\nSavings goal: ${self.user_info['savings_goal']}"
        
        return summary
    
    def get_financial_summary(self):
        """Provide a summary of financial information gathered"""
        summary = "Financial Summary:\n"
        if self.user_info['income']:
            summary += f"• Monthly Income: ${self.user_info['income']}\n"
        else:
            summary += "• Income: Not specified yet\n"
            
        if self.user_info['savings_goal']:
            summary += f"• Savings Goal: ${self.user_info['savings_goal']}\n"
        else:
            summary += "• Savings Goal: Not set yet\n"
            
        return summary

def interactive_chat():
    """Run an interactive chat session"""
    chatbot = NoAPIChatbot()
    
    print("\n💬 BUDGET HELPER CHATBOT - NO API REQUIRED!")
    print("=" * 60)
    print("I can help with:")
    print("• Budget planning 💰")
    print("• Savings goals 🏆") 
    print("• Expense tracking 📊")
    print("• Project assistance 🛠️")
    print("\nCommands: 'summary', 'financial', 'clear', 'quit'")
    print("=" * 60)
    
    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() == 'quit':
            print("Chatbot: Goodbye! Happy budgeting! 👋")
            break
        elif user_input.lower() == 'summary':
            summary = chatbot.get_conversation_summary()
            print(f"Chatbot: {summary}")
            continue
        elif user_input.lower() == 'financial':
            summary = chatbot.get_financial_summary()
            print(f"Chatbot: {summary}")
            continue
        elif user_input.lower() == 'clear':
            chatbot.conversation_history = []
            chatbot.user_info = {'income': None, 'savings_goal': None, 'budget_categories': []}
            print("Chatbot: Conversation cleared! Fresh start! 🆕")
            continue
        
        response = chatbot.get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    print("🤖 BUDGET HELPER CHATBOT - 100% OFFLINE, NO APIs NEEDED!")
    interactive_chat()