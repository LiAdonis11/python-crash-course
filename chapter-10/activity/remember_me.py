from pathlib import Path
import json

def get_new_username(path):
    """Verify if the username exist"""
    return get_user_info(path)
    
def get_stored_user_info(path):
    """Get stored username if available."""
    if path.exists():
        contents = path.read_text()
        if contents:
            user_info = json.loads(contents)
            return user_info
    else:
        return None

def get_user_info(path):
    """Asking for information"""
    username = ''
    role = ''
    language = ''
    
    user_info = {
        'username' : username,
        'role' : role,
        'language' : language
    }
    user_info['username'] = input('Whats your name? ')
    user_info['role'] = input('Whats your role? ')
    user_info['language'] = input('Whats your favorite programming languge? ')
    contents = json.dumps(user_info)
    path.write_text(contents)
    return user_info

def greet_user():
    """Greet users with there name."""
    path = Path('json_files/info.json')
    user_info = get_stored_user_info(path)
    if user_info:
        print("Type 'yes' if you own the username, type 'no' otherwise")
        verify = input(f"Is this your username ({user_info['username']})? ")       
        if verify == "yes":
            print(f"Welcome back, {user_info['username']}, \n\tRole: {user_info['role']} \n\tFavorite programming language: { user_info['language']}!")
        else:
            user_info = get_new_username(path)
            print(f"We will remember you when you comebeack, {user_info['username']}!")
             
greet_user()

    