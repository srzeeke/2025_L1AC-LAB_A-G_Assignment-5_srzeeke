from datetime import datetime
from typing import Dict, List, Optional


class SmartLight:
    """
    A smart light class with intelligent behaviors.
    
    Attributes:
        name (str): The name of the light
        status (bool): On/Off status (True = on, False = off)
        brightness (int): Brightness level (0-100)
        history (list): Log of actions performed on the light
    """
    
    def __init__(self, name: str = "Smart Light"):
        """Initialize a SmartLight instance."""
        self.name = name
        self.status = False  # Off by default
        self.brightness = 50  # Default brightness
        self.history: List[Dict[str, str]] = []
        self._log_action("Light initialized")
    
    def toggle(self) -> bool:
        """
        Toggle the light on/off.
        
        Returns:
            bool: The new status (True = on, False = off)
        """
        self.status = not self.status
        self._log_action(f"Turned {'on' if self.status else 'off'}")
        return self.status
    
    def turn_on(self) -> bool:
        """Turn the light on."""
        if not self.status:
            self.status = True
            self._log_action("Turned on")
        return self.status
    
    def turn_off(self) -> bool:
        """Turn the light off."""
        if self.status:
            self.status = False
            self._log_action("Turned off")
        return self.status
    
    def set_brightness(self, level: int) -> int:
        """
        Set the brightness level with validation.
        
        Intelligent behaviors:
        - Auto-turns on if brightness > 0 and light is off
        - Auto-turns off if brightness = 0 and light is on
        
        Args:
            level (int): Brightness level (0-100)
            
        Returns:
            int: The new brightness level
            
        Raises:
            ValueError: If brightness is not between 0 and 100
        """
        # Validate input range
        if not isinstance(level, int) or level < 0 or level > 100:
            raise ValueError("Brightness must be an integer between 0 and 100")
        
        # Intelligent behavior: auto-turn on if setting brightness while off
        if not self.status and level > 0:
            self.status = True
            self._log_action("Auto-turned on when brightness set")
        
        # Intelligent behavior: turn off if brightness set to 0
        if level == 0 and self.status:
            self.status = False
            self._log_action("Auto-turned off (brightness = 0)")
        
        self.brightness = level
        self._log_action(f"Brightness set to {level}%")
        return self.brightness
    
    def dim(self, amount: int = 20) -> int:
        """
        Decrease brightness by specified amount.
        
        Args:
            amount (int): Amount to decrease (default: 20)
            
        Returns:
            int: The new brightness level
        """
        new_level = max(0, self.brightness - amount)
        return self.set_brightness(new_level)
    
    def brighten(self, amount: int = 20) -> int:
        """
        Increase brightness by specified amount.
        
        Args:
            amount (int): Amount to increase (default: 20)
            
        Returns:
            int: The new brightness level
        """
        new_level = min(100, self.brightness + amount)
        return self.set_brightness(new_level)
    
    def get_status(self) -> Dict[str, any]:
        """
        Get the current status of the light.
        
        Returns:
            dict: Dictionary containing light status information
        """
        return {
            "name": self.name,
            "status": "on" if self.status else "off",
            "brightness": self.brightness,
            "actual_brightness": self.brightness if self.status else 0
        }
    
    def get_history(self, limit: Optional[int] = None) -> List[Dict[str, str]]:
        """
        Get the action history.
        
        Args:
            limit (int, optional): Maximum number of recent actions to return
            
        Returns:
            list: List of action dictionaries with timestamp and action
        """
        if limit:
            return self.history[-limit:]
        return self.history
    
    def clear_history(self) -> None:
        """Clear the action history."""
        self.history.clear()
        self._log_action("History cleared")
    
    def _log_action(self, action: str) -> None:
        """
        Log an action to the history.
        
        Args:
            action (str): Description of the action
        """
        self.history.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "action": action
        })
    
    def __str__(self) -> str:
        """String representation of the light."""
        status_info = self.get_status()
        return (f"{status_info['name']}: {status_info['status'].upper()} "
                f"(Brightness: {status_info['actual_brightness']}%)")
    
    def __repr__(self) -> str:
        """Developer-friendly representation."""
        return f"SmartLight(name='{self.name}', status={self.status}, brightness={self.brightness})"


# Demo usage
if __name__ == "__main__":
    print("=== SmartLight Demo ===\n")
    
    # Create a smart light
    living_room = SmartLight("Living Room Light")
    print(f"Created: {living_room}\n")
    
    # Turn on the light
    living_room.turn_on()
    print(f"After turning on: {living_room}\n")
    
    # Set brightness
    living_room.set_brightness(75)
    print(f"After setting brightness to 75%: {living_room}\n")
    
    # Dim the light
    living_room.dim(25)
    print(f"After dimming by 25%: {living_room}\n")
    
    # Brighten the light
    living_room.brighten(30)
    print(f"After brightening by 30%: {living_room}\n")
    
    # Test intelligent behavior: setting brightness when off
    living_room.turn_off()
    print(f"Turned off: {living_room}")
    living_room.set_brightness(60)
    print(f"Set brightness to 60% (auto-turned on): {living_room}\n")
    
    # Test intelligent behavior: setting brightness to 0
    living_room.set_brightness(0)
    print(f"Set brightness to 0 (auto-turned off): {living_room}\n")
    
    # Show history
    print("=== Action History ===")
    for entry in living_room.get_history():
        print(f"[{entry['timestamp']}] {entry['action']}")
    
    # Test validation
    print("\n=== Testing Validation ===")
    try:
        living_room.set_brightness(150)
    except ValueError as e:
        print(f"Error caught: {e}")
    
    try:
        living_room.set_brightness(-10)
    except ValueError as e:
        print(f"Error caught: {e}")
    
    print("\n=== Demo Complete ===")