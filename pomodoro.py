"""
Pomodoro Timer Application
==========================
A beginner-friendly desktop Pomodoro timer built with Python and Tkinter.

The Pomodoro Technique:
- Work for 25 minutes
- Take a 5-minute break
- Repeat!

Author: Allain-afk
Date: January 2026
"""

import tkinter as tk
from tkinter import font
import winsound  # Windows-specific sound library

# =============================================================================
# TIMER CONFIGURATION (in seconds)
# =============================================================================
# You can easily modify these values to customize your timer!
WORK_DURATION = 25 * 60      # 25 minutes in seconds
BREAK_DURATION = 5 * 60      # 5 minutes in seconds

# =============================================================================
# COLOR THEME CONFIGURATION
# =============================================================================
# Colors for different modes - easy to customize!
COLORS = {
    # Background colors
    'bg_main': '#F5F5F5',           # Light gray background
    'bg_work': '#FFEBEE',           # Soft red/pink for work mode
    'bg_break': '#E8F5E9',          # Soft green for break mode
    
    # Accent colors
    'accent_work': '#E53935',       # Red accent for work
    'accent_break': '#43A047',      # Green accent for break
    
    # Text colors
    'text_dark': '#212121',         # Dark text
    'text_light': '#FFFFFF',        # Light text for buttons
    
    # Button colors
    'btn_start': '#4CAF50',         # Green for start
    'btn_pause': '#FF9800',         # Orange for pause
    'btn_reset': '#9E9E9E',         # Gray for reset
}


class PomodoroTimer:
    """
    Main Pomodoro Timer Application Class
    
    This class handles both the timer logic and the user interface.
    For beginners: A class is like a blueprint that bundles related
    data (variables) and functions (methods) together.
    """
    
    def __init__(self, root):
        """
        Initialize the Pomodoro Timer application.
        
        Args:
            root: The main Tkinter window
        """
        # Store reference to main window
        self.root = root
        
        # Configure the main window
        self.root.title("🍅 Pomodoro Timer")
        self.root.geometry("400x500")
        self.root.resizable(False, False)  # Fixed window size
        self.root.configure(bg=COLORS['bg_main'])
        
        # =================================================================
        # TIMER STATE VARIABLES
        # =================================================================
        # These variables track the current state of the timer
        
        self.is_running = False          # Is the timer currently running?
        self.is_work_mode = True         # True = Work, False = Break
        self.time_remaining = WORK_DURATION  # Seconds left on timer
        self.after_id = None             # Stores the scheduled callback ID
        
        # =================================================================
        # CREATE THE USER INTERFACE
        # =================================================================
        self.create_widgets()
        
        # Update display to show initial state
        self.update_display()
    
    def create_widgets(self):
        """
        Create and arrange all UI elements (widgets).
        
        Tkinter widgets are organized in frames for better layout control.
        """
        # =================================================================
        # TITLE SECTION
        # =================================================================
        # Frame to hold the title
        self.title_frame = tk.Frame(self.root, bg=COLORS['bg_main'])
        self.title_frame.pack(pady=20)
        
        # App title label
        self.title_label = tk.Label(
            self.title_frame,
            text="🍅 Pomodoro Timer",
            font=("Segoe UI", 24, "bold"),
            bg=COLORS['bg_main'],
            fg=COLORS['text_dark']
        )
        self.title_label.pack()
        
        # =================================================================
        # MODE INDICATOR SECTION
        # =================================================================
        # This shows "Work Time" or "Break Time"
        self.mode_frame = tk.Frame(self.root, bg=COLORS['bg_main'])
        self.mode_frame.pack(pady=10)
        
        self.mode_label = tk.Label(
            self.mode_frame,
            text="Work Time",
            font=("Segoe UI", 18, "bold"),
            bg=COLORS['bg_work'],
            fg=COLORS['accent_work'],
            padx=30,
            pady=10
        )
        self.mode_label.pack()
        
        # =================================================================
        # TIMER DISPLAY SECTION
        # =================================================================
        # Large timer display showing MM:SS
        self.timer_frame = tk.Frame(
            self.root,
            bg=COLORS['bg_work'],
            padx=40,
            pady=30
        )
        self.timer_frame.pack(pady=30)
        
        self.timer_label = tk.Label(
            self.timer_frame,
            text="25:00",
            font=("Consolas", 72, "bold"),  # Monospace font for consistent width
            bg=COLORS['bg_work'],
            fg=COLORS['accent_work']
        )
        self.timer_label.pack()
        
        # =================================================================
        # CONTROL BUTTONS SECTION
        # =================================================================
        self.button_frame = tk.Frame(self.root, bg=COLORS['bg_main'])
        self.button_frame.pack(pady=20)
        
        # Common button styling
        button_font = ("Segoe UI", 12, "bold")
        button_width = 10
        button_pady = 10
        
        # START Button
        self.start_button = tk.Button(
            self.button_frame,
            text="▶ Start",
            font=button_font,
            width=button_width,
            bg=COLORS['btn_start'],
            fg=COLORS['text_light'],
            activebackground='#388E3C',  # Darker green when clicked
            activeforeground=COLORS['text_light'],
            relief=tk.FLAT,              # Flat, modern look
            cursor="hand2",              # Hand cursor on hover
            command=self.start_timer     # Function to call when clicked
        )
        self.start_button.pack(side=tk.LEFT, padx=5, pady=button_pady)
        
        # PAUSE Button
        self.pause_button = tk.Button(
            self.button_frame,
            text="⏸ Pause",
            font=button_font,
            width=button_width,
            bg=COLORS['btn_pause'],
            fg=COLORS['text_light'],
            activebackground='#F57C00',  # Darker orange when clicked
            activeforeground=COLORS['text_light'],
            relief=tk.FLAT,
            cursor="hand2",
            command=self.pause_timer,
            state=tk.DISABLED            # Initially disabled
        )
        self.pause_button.pack(side=tk.LEFT, padx=5, pady=button_pady)
        
        # RESET Button
        self.reset_button = tk.Button(
            self.button_frame,
            text="↺ Reset",
            font=button_font,
            width=button_width,
            bg=COLORS['btn_reset'],
            fg=COLORS['text_light'],
            activebackground='#757575',  # Darker gray when clicked
            activeforeground=COLORS['text_light'],
            relief=tk.FLAT,
            cursor="hand2",
            command=self.reset_timer
        )
        self.reset_button.pack(side=tk.LEFT, padx=5, pady=button_pady)
        
        # =================================================================
        # SESSION INFO SECTION
        # =================================================================
        self.info_frame = tk.Frame(self.root, bg=COLORS['bg_main'])
        self.info_frame.pack(pady=20)
        
        self.info_label = tk.Label(
            self.info_frame,
            text="Work: 25 min  |  Break: 5 min",
            font=("Segoe UI", 10),
            bg=COLORS['bg_main'],
            fg='#757575'
        )
        self.info_label.pack()
        
        # Instructions label
        self.instructions_label = tk.Label(
            self.info_frame,
            text="Press Start to begin your focus session!",
            font=("Segoe UI", 10, "italic"),
            bg=COLORS['bg_main'],
            fg='#9E9E9E'
        )
        self.instructions_label.pack(pady=10)
    
    # =========================================================================
    # TIMER LOGIC METHODS
    # =========================================================================
    
    def start_timer(self):
        """
        Start or resume the timer.
        
        This method:
        1. Sets the running state to True
        2. Updates button states
        3. Begins the countdown
        """
        if not self.is_running:
            self.is_running = True
            
            # Update button states
            self.start_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)
            
            # Update instructions
            mode_text = "Focus!" if self.is_work_mode else "Relax!"
            self.instructions_label.config(text=mode_text)
            
            # Start the countdown
            self.countdown()
    
    def pause_timer(self):
        """
        Pause the timer.
        
        This method:
        1. Stops the countdown
        2. Updates button states
        3. Keeps the remaining time intact
        """
        if self.is_running:
            self.is_running = False
            
            # Cancel the scheduled countdown callback
            if self.after_id:
                self.root.after_cancel(self.after_id)
                self.after_id = None
            
            # Update button states
            self.start_button.config(state=tk.NORMAL)
            self.pause_button.config(state=tk.DISABLED)
            
            # Update instructions
            self.instructions_label.config(text="Paused - Press Start to continue")
    
    def reset_timer(self):
        """
        Reset the timer to its initial state.
        
        This method:
        1. Stops any running timer
        2. Resets to work mode
        3. Resets the time to 25 minutes
        4. Updates the display
        """
        # Stop the timer if running
        self.is_running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        
        # Reset to work mode
        self.is_work_mode = True
        self.time_remaining = WORK_DURATION
        
        # Update button states
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED)
        
        # Update display
        self.update_display()
        
        # Update instructions
        self.instructions_label.config(text="Timer reset - Press Start to begin!")
    
    def countdown(self):
        """
        Main countdown logic - called every second while timer is running.
        
        This uses Tkinter's after() method which:
        - Schedules a function to run after a delay
        - Does NOT block the UI (unlike time.sleep())
        - Is the safe way to do timing in Tkinter
        """
        if self.is_running and self.time_remaining > 0:
            # Decrease time by 1 second
            self.time_remaining -= 1
            
            # Update the display
            self.update_display()
            
            # Schedule next countdown tick in 1000ms (1 second)
            # Store the ID so we can cancel it if needed
            self.after_id = self.root.after(1000, self.countdown)
        
        elif self.is_running and self.time_remaining <= 0:
            # Timer completed! Switch modes
            self.timer_complete()
    
    def timer_complete(self):
        """
        Handle timer completion.
        
        This method:
        1. Plays a notification sound
        2. Switches between work and break modes
        3. Automatically starts the next session
        """
        # Play notification sound (non-blocking)
        self.play_notification_sound()
        
        # Switch modes
        if self.is_work_mode:
            # Work session completed -> Start break
            self.is_work_mode = False
            self.time_remaining = BREAK_DURATION
            self.instructions_label.config(text="Work done! Time for a break!")
        else:
            # Break completed -> Start work
            self.is_work_mode = True
            self.time_remaining = WORK_DURATION
            self.instructions_label.config(text="Break over! Back to work!")
        
        # Update display with new mode colors
        self.update_display()
        
        # Continue with next session automatically
        self.after_id = self.root.after(1000, self.countdown)
    
    def update_display(self):
        """
        Update all visual elements based on current timer state.
        
        This method:
        1. Formats and displays the time
        2. Updates colors based on current mode
        3. Updates the mode label text
        """
        # =================================================================
        # FORMAT TIME AS MM:SS
        # =================================================================
        minutes = self.time_remaining // 60  # Integer division for minutes
        seconds = self.time_remaining % 60   # Remainder for seconds
        time_string = f"{minutes:02d}:{seconds:02d}"  # Format with leading zeros
        
        self.timer_label.config(text=time_string)
        
        # =================================================================
        # UPDATE COLORS BASED ON MODE
        # =================================================================
        if self.is_work_mode:
            # Work mode colors (red/pink theme)
            bg_color = COLORS['bg_work']
            accent_color = COLORS['accent_work']
            mode_text = "Work Time"
        else:
            # Break mode colors (green theme)
            bg_color = COLORS['bg_break']
            accent_color = COLORS['accent_break']
            mode_text = "Break Time"
        
        # Apply colors to widgets
        self.mode_label.config(
            text=mode_text,
            bg=bg_color,
            fg=accent_color
        )
        self.timer_frame.config(bg=bg_color)
        self.timer_label.config(bg=bg_color, fg=accent_color)
    
    def play_notification_sound(self):
        """
        Play a notification sound when a session ends.
        
        Uses Windows winsound library with SND_ASYNC flag
        so the sound plays without blocking the UI.
        
        winsound.MessageBeep() plays a short system sound
        that is non-intrusive and doesn't require external files.
        """
        try:
            # Play system asterisk sound (pleasant notification)
            # SND_ASYNC makes it non-blocking
            winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
        except Exception as e:
            # If sound fails, just continue (don't crash the app)
            # This can happen on systems with no audio
            print(f"Could not play sound: {e}")


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================
# This is where the program starts when you run it

if __name__ == "__main__":
    """
    Main entry point of the application.
    
    if __name__ == "__main__":
        This check ensures this code only runs when the file is executed directly,
        not when it's imported as a module by another file.
    """
    
    # Create the main window
    root = tk.Tk()
    
    # Create the Pomodoro Timer application
    app = PomodoroTimer(root)
    
    # Start the Tkinter event loop
    # This keeps the window open and responsive to user input
    root.mainloop()
