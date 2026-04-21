class Event:
    def __init__(self, name, data):
        self.name = name
        self.data = data

class EventReplaySystem:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def replay_events(self):
        for event in self.events:
            print(f"Event: {event.name}, Data: {event.data}")

    def get_events(self):
        return self.events

class UserInterface:
    def __init__(self, event_replay_system):
        self.event_replay_system = event_replay_system

    def add_event(self, name, data):
        event = Event(name, data)
        self.event_replay_system.add_event(event)

    def replay_events(self):
        self.event_replay_system.replay_events()

    def get_events(self):
        return self.event_replay_system.get_events()

def main():
    event_replay_system = EventReplaySystem()
    user_interface = UserInterface(event_replay_system)
    while True:
        print("1. Add event")
        print("2. Replay events")
        print("3. Get events")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter event name: ")
            data = input("Enter event data: ")
            user_interface.add_event(name, data)
        elif choice == "2":
            user_interface.replay_events()
        elif choice == "3":
            events = user_interface.get_events()
            for i, event in enumerate(events):
                print(f"Event {i+1}: {event.name}, Data: {event.data}")
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()