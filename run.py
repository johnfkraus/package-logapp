import logging

from idgeneratorloaderapp import (
    generate_password,
    generate_guid,
    generate_credit_card_number,
    generate_object_id,
    generate_pin_number,
    load_config,
    SingletonLogger,
    SingletonLogger2,
    LoggerBuilder
)



logger = SingletonLogger.get_logger()

logger.info(load_config())
#print(load_config())

print(generate_password(length=8))

print(generate_guid())

builder = (
    LoggerBuilder()
    .name("my_app")
    .level(logging.DEBUG)
    .log_dir("logs")
    .filename("my_app.log")
    .rotation(when="midnight", interval=1, backup_count=14)
    .format("%(asctime)s [%(levelname)s] %(name)s:%(lineno)d - %(message)s")
    .console_level(logging.INFO)
)

logger = SingletonLogger2.configure(builder)

logger.debug("Debug message (file only, not console)")
logger.info("Info message (file and console)")
logger.error("Error message (file and console)")
