import os
from signalbot import SignalBot
from commands import (
    PingCommand,
    AiQueryCommand,
)
import logging
logging.getLogger().setLevel(logging.INFO)
logging.getLogger("apscheduler").setLevel(logging.WARNING)
def main():
    signal_service = os.environ.get('SIGNAL_SERVICE') 
    phone_number = os.environ.get('SIGNAL_PHONE_NUMBER')
    if not signal_service or not phone_number:
        raise ValueError("Environment variables SIGNAL_SERVICE and SIGNAL_PHONE_NUMBER must be set")
    config = {
        "signal_service": signal_service,
        "phone_number": phone_number,
        "storage": {
            "type": "redis",
            "redis_host": os.environ.get('REDIS_HOST', 'localhost'),
            "redis_port": os.environ.get('REDIS_PORT', "6379"),
            "redis_db": os.environ.get('REDIS_DB', "0"),
        },
    }
    bot = SignalBot(config)
    bot.register(PingCommand())
    bot.register(AiQueryCommand())
    bot.start()
if __name__ == "__main__":
    main()
