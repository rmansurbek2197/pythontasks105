class Event:
    def __init__(self, name):
        self.name = name
        self.handlers = []

    def add_handler(self, handler):
        self.handlers.append(handler)

    def remove_handler(self, handler):
        self.handlers.remove(handler)

    def dispatch(self, *args, **kwargs):
        for handler in self.handlers:
            handler(*args, **kwargs)


class EventHandler:
    def __init__(self, name):
        self.name = name

    def handle(self, *args, **kwargs):
        print(f"{self.name} handling event")


class UserCreatedEvent(Event):
    def __init__(self):
        super().__init__("UserCreated")


class UserDeletedEvent(Event):
    def __init__(self):
        super().__init__("UserDeleted")


class UserService:
    def __init__(self):
        self.user_created_event = UserCreatedEvent()
        self.user_deleted_event = UserDeletedEvent()

    def create_user(self, user):
        print(f"User {user} created")
        self.user_created_event.dispatch(user)

    def delete_user(self, user):
        print(f"User {user} deleted")
        self.user_deleted_event.dispatch(user)


class Logger(EventHandler):
    def handle(self, *args, **kwargs):
        super().handle(*args, **kwargs)
        print(f"Logged: {args[0]}")


class Notifier(EventHandler):
    def handle(self, *args, **kwargs):
        super().handle(*args, **kwargs)
        print(f"Notified: {args[0]}")


def main():
    user_service = UserService()
    logger = Logger("Logger")
    notifier = Notifier("Notifier")
    user_service.user_created_event.add_handler(logger.handle)
    user_service.user_created_event.add_handler(notifier.handle)
    user_service.create_user("John")
    user_service.user_created_event.remove_handler(logger.handle)
    user_service.create_user("Jane")


if __name__ == "__main__":
    main()