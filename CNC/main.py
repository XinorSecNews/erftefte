import os
import shutil
import sys
import msvcrt
import time
import subprocess

# ANSI codes for colors and styles
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BRIGHT_BLACK = '\033[90m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    BG_GREEN = '\033[42m'
    BG_RED = '\033[41m'

def clear_screen():
    """Clears the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def center_text(text, width=None):
    """Centers text on screen. For multiple lines, centers the block as a whole."""
    if width is None:
        width = shutil.get_terminal_size().columns
    
    lines = [line.rstrip() for line in text.split('\n')]
    max_len = max(len(line) for line in lines) if lines else 0
    padding = (width - max_len) // 2 if max_len > 0 else 0
    
    centered_lines = []
    for line in lines:
        # Pad la dreapta pana la max_len ca blocul sa fie dreptunghi
        padded_line = line + ' ' * (max_len - len(line)) if max_len > 0 else line
        centered_lines.append((' ' * padding + padded_line) if padding > 0 else padded_line)
    
    return '\n'.join(centered_lines)

def get_menu_choice(menu_items):
    """Gets user choice by number"""
    terminal_width = shutil.get_terminal_size().columns
    
    while True:
        choice_prompt = Colors.CYAN + "Select option" + Colors.RESET + ": "
        padding = (terminal_width - len(choice_prompt) - 10) // 2
        print(' ' * padding + choice_prompt, end='', flush=True)
        
        choice = ""
        while True:
            if msvcrt.kbhit():
                char = msvcrt.getch()
                
                # Enter
                if char == b'\r':
                    print()
                    if choice:
                        try:
                            num = int(choice)
                            if num == 0:
                                return None
                            elif 1 <= num <= len(menu_items):
                                return num - 1
                            else:
                                print(' ' * padding + Colors.RED + f"Invalid number! Enter 1-{len(menu_items)} or 0 to exit" + Colors.RESET)
                                time.sleep(1)
                                break  # Restart outer loop
                        except ValueError:
                            print(' ' * padding + Colors.RED + "Enter numbers only!" + Colors.RESET)
                            time.sleep(1)
                            break  # Restart outer loop
                    else:
                        print(' ' * padding + Colors.RED + "Enter a number!" + Colors.RESET)
                        time.sleep(1)
                        break  # Restart outer loop
                
                # Backspace
                elif char == b'\x08':
                    if len(choice) > 0:
                        choice = choice[:-1]
                        print('\b \b', end='', flush=True)
                
                # ESC
                elif char == b'\x1b':
                    print()
                    return None
                
                # Numere
                else:
                    try:
                        char_str = char.decode('utf-8')
                        if char_str.isdigit():
                            choice += char_str
                            print(char_str, end='', flush=True)
                    except:
                        pass
            
            time.sleep(0.01)  # Small delay to save CPU

def display_ascii_art():
    """Displays centered ASCII art"""
    ascii_art = """███████╗██████╗ ██████╗     ██████╗  ██████╗ ████████╗███╗   ██╗███████╗████████╗
██╔════╝╚════██╗╚════██╗    ██╔══██╗██╔═══██╗╚══██╔══╝████╗  ██║██╔════╝╚══██╔══╝
█████╗   █████╔╝ █████╔╝    ██████╔╝██║   ██║   ██║   ██╔██╗ ██║█████╗     ██║
██╔══╝  ██╔═══╝ ██╔═══╝     ██╔══██╗██║   ██║   ██║   ██║╚██╗██║██╔══╝     ██║
██║     ███████╗███████╗    ██████╔╝╚██████╔╝   ██║   ██║ ╚████║███████╗   ██║
╚═╝     ╚══════╝╚══════╝    ╚═════╝  ╚═════╝    ╚═╝   ╚═╝  ╚═══╝╚══════╝   ╚═╝"""
    
    terminal_width = shutil.get_terminal_size().columns
    terminal_height = shutil.get_terminal_size().lines
    
    # Calculate perfect centering
    art_lines = len(ascii_art.split('\n'))
    vertical_padding = max(2, (terminal_height - art_lines - 10) // 2)  # -10 for menu and space
    
    # Display vertical padding
    print('\n' * vertical_padding)
    
    # Center and display ASCII art
    centered_art = center_text(ascii_art, terminal_width)
    print(Colors.GREEN + Colors.BOLD + centered_art + Colors.RESET)
    print()

def display_menu(menu_items):
    """Displays interactive tree menu with numbers"""
    terminal_width = shutil.get_terminal_size().columns
    
    # Display menu options in tree format with numbers
    for i, item in enumerate(menu_items):
        padding = (terminal_width - 50) // 2
        
        # Determine tree symbol
        if i == len(menu_items) - 1:
            # Last element
            tree_symbol = "└── "
        else:
            tree_symbol = "├── "
        
        # Format with number
        number = Colors.CYAN + Colors.BOLD + f"[{i+1}]" + Colors.RESET
        prefix = Colors.WHITE + tree_symbol + number + " " + Colors.RESET
        text = Colors.WHITE + f"{item['name']:<40}" + Colors.RESET
        print(' ' * padding + prefix + text)
    
    print()
    # Instructions
    instructions = "Enter number to select | 0 to exit"
    inst_padding = (terminal_width - len(instructions)) // 2
    print(' ' * inst_padding + Colors.BRIGHT_BLACK + instructions + Colors.RESET)

def get_user_input(prompt, default_value=""):
    """Gets user input"""
    terminal_width = shutil.get_terminal_size().columns
    padding = (terminal_width - len(prompt) - 50) // 2
    
    print(' ' * padding + Colors.CYAN + prompt + Colors.RESET, end='')
    if default_value:
        print(Colors.BRIGHT_BLACK + f" [{default_value}]" + Colors.RESET, end='')
    print(': ', end='', flush=True)
    
    # Read user input
    input_line = ""
    while True:
        if msvcrt.kbhit():
            char = msvcrt.getch()
            
            # Enter
            if char == b'\r':
                print()
                return input_line if input_line else default_value
            
            # Backspace
            elif char == b'\x08':
                if len(input_line) > 0:
                    input_line = input_line[:-1]
                    print('\b \b', end='', flush=True)
            
            # ESC - cancel
            elif char == b'\x1b':
                return None
            
            # Normal characters
            else:
                try:
                    char_str = char.decode('utf-8')
                    if char_str.isprintable():
                        input_line += char_str
                        print(char_str, end='', flush=True)
                except:
                    pass

def launch_attack(attack_type, target, port, threads, duration):
    """Launches the actual attack using the corresponding module"""
    folder_map = {
        'Layer 7': 'layer7',
        'Layer 4': 'layer4',
        'TCP': 'tcp',
        'UDP': 'udp',
        'HTTP': 'http',
        'OVH': 'ovh',
        'CLF': 'clf',
        'Aternos': 'aternos'
    }
    
    folder = folder_map.get(attack_type, attack_type.lower())
    attack_file = os.path.join('attacks', folder, 'attack.py')
    
    if os.path.exists(attack_file):
        try:
            # Run attack in subprocess
            subprocess.run([
                sys.executable, attack_file,
                '--target', target,
                '--port', port,
                '--threads', threads,
                '--duration', duration
            ], check=True)
        except subprocess.CalledProcessError as e:
            raise Exception(f"Error launching attack: {e}")
    else:
        raise Exception(f"Attack module not found: {attack_file}")

def show_attack_menu(attack_type, folder=None):
    """Displays submenu for selected attack type"""
    clear_screen()
    
    terminal_width = shutil.get_terminal_size().columns
    terminal_height = shutil.get_terminal_size().lines
    
    # Display centered ASCII art
    ascii_art = """███████╗██████╗ ██████╗     ██████╗  ██████╗ ████████╗███╗   ██╗███████╗████████╗
██╔════╝╚════██╗╚════██╗    ██╔══██╗██╔═══██╗╚══██╔══╝████╗  ██║██╔════╝╚══██╔══╝
█████╗   █████╔╝ █████╔╝    ██████╔╝██║   ██║   ██║   ██╔██╗ ██║█████╗     ██║
██╔══╝  ██╔═══╝ ██╔═══╝     ██╔══██╗██║   ██║   ██║   ██║╚██╗██║██╔══╝     ██║
██║     ███████╗███████╗    ██████╔╝╚██████╔╝   ██║   ██║ ╚████║███████╗   ██║
╚═╝     ╚══════╝╚══════╝    ╚═════╝  ╚═════╝    ╚═╝   ╚═╝  ╚═══╝╚══════╝   ╚═╝"""
    
    art_lines = len(ascii_art.split('\n'))
    vertical_padding = max(2, (terminal_height - art_lines - 20) // 2)
    
    print('\n' * vertical_padding)
    centered_art = center_text(ascii_art, terminal_width)
    print(Colors.GREEN + Colors.BOLD + centered_art + Colors.RESET)
    print()
    
    # Get user input
    target_input = get_user_input("Enter IP or URL", "192.168.1.1")
    if target_input is None:  # ESC pressed
        return
    
    # Default port logic
    default_port = "80"
    if attack_type == 'Aternos':
        default_port = "25565"

    port_input = get_user_input("Enter Port", default_port)
    if port_input is None:  # ESC pressed
        return
    
    threads_input = get_user_input("Enter number of threads", "1000")
    if threads_input is None:  # ESC pressed
        return
    
    duration_input = get_user_input("Enter duration (e.g., 60s)", "60s")
    if duration_input is None:  # ESC pressed
        return
    
    # Display final configuration
    clear_screen()
    print('\n' * vertical_padding)
    centered_art = center_text(ascii_art, terminal_width)
    print(Colors.GREEN + Colors.BOLD + centered_art + Colors.RESET)
    print()
    
    # Attack configurations
    configs = [
        ("Target", target_input),
        ("Port", port_input),
        ("Threads", threads_input),
        ("Duration", duration_input),
        ("Method", attack_type)
    ]
    
    for label, value in configs:
        line = f"  {Colors.CYAN}{label}:{Colors.RESET} {Colors.YELLOW}{value}{Colors.RESET}"
        padding = (terminal_width - len(line)) // 2
        print(' ' * padding + line)
    
    print()
    print(' ' * ((terminal_width - 50) // 2) + Colors.GREEN + "Attack initiated successfully!" + Colors.RESET)
    print()
    
    # Launch actual attack
    try:
        launch_attack(attack_type, target_input, port_input, threads_input, duration_input)
    except Exception as e:
        print(' ' * ((terminal_width - 50) // 2) + Colors.RED + f"Error: {str(e)}" + Colors.RESET)
    
    print()
    print(' ' * ((terminal_width - 30) // 2) + Colors.BRIGHT_BLACK + "Press any key to return..." + Colors.RESET)
    
    # Wait for input
    while True:
        if msvcrt.kbhit():
            msvcrt.getch()
            break
        time.sleep(0.1)

def main():
    clear_screen()
    
    # Menu options
    menu_items = [
        {'name': 'Layer 7 Attack', 'type': 'Layer 7', 'folder': 'layer7'},
        {'name': 'Layer 4 Attack', 'type': 'Layer 4', 'folder': 'layer4'},
        {'name': 'TCP Flood', 'type': 'TCP', 'folder': 'tcp'},
        {'name': 'UDP Flood', 'type': 'UDP', 'folder': 'udp'},
        {'name': 'HTTP Attack', 'type': 'HTTP', 'folder': 'http'},
        {'name': 'OVH Bypass', 'type': 'OVH', 'folder': 'ovh'},
        {'name': 'CLF Attack', 'type': 'CLF', 'folder': 'clf'},
        {'name': 'Aternos Bypass', 'type': 'Aternos', 'folder': 'aternos'},
        {'name': 'Exit', 'type': 'EXIT', 'folder': None}
    ]
    
    while True:
        clear_screen()
        terminal_height = shutil.get_terminal_size().lines
        terminal_width = shutil.get_terminal_size().columns
        
        # Display centered ASCII art
        ascii_art = """███████╗██████╗ ██████╗     ██████╗  ██████╗ ████████╗███╗   ██╗███████╗████████╗
██╔════╝╚════██╗╚════██╗    ██╔══██╗██╔═══██╗╚══██╔══╝████╗  ██║██╔════╝╚══██╔══╝
█████╗   █████╔╝ █████╔╝    ██████╔╝██║   ██║   ██║   ██╔██╗ ██║█████╗     ██║
██╔══╝  ██╔═══╝ ██╔═══╝     ██╔══██╗██║   ██║   ██║   ██║╚██╗██║██╔══╝     ██║
██║     ███████╗███████╗    ██████╔╝╚██████╔╝   ██║   ██║ ╚████║███████╗   ██║
╚═╝     ╚══════╝╚══════╝    ╚═════╝  ╚═════╝    ╚═╝   ╚═╝  ╚═══╝╚══════╝   ╚═╝"""
        
        art_lines = len(ascii_art.split('\n'))
        vertical_padding = max(2, (terminal_height - art_lines - 12) // 2)
        
        print('\n' * vertical_padding)
        centered_art = center_text(ascii_art, terminal_width)
        print(Colors.GREEN + Colors.BOLD + centered_art + Colors.RESET)
        print()
        
        display_menu(menu_items)
        
        # Wait for user input
        selected_index = get_menu_choice(menu_items)
        
        if selected_index is None:
            clear_screen()
            print(Colors.RED + Colors.BOLD + center_text("Goodbye!") + Colors.RESET)
            sys.exit(0)
        
        selected_item = menu_items[selected_index]
        if selected_item['type'] == 'EXIT':
            clear_screen()
            print(Colors.RED + Colors.BOLD + center_text("Goodbye!") + Colors.RESET)
            sys.exit(0)
        else:
            show_attack_menu(selected_item['type'], selected_item.get('folder', selected_item['type'].lower()))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear_screen()
        print(Colors.RED + Colors.BOLD + center_text("Goodbye!") + Colors.RESET)
        sys.exit(0) 
