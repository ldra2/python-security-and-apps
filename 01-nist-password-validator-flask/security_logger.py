"""Module for logging security-related events like failed login attempts."""
import logging

# Crear un logger independiente para evitar conflictos con Flask
logger = logging.getLogger('security_logger')
logger.setLevel(logging.INFO)

# Evitar duplicación de manejadores si ya existen
if not logger.handlers:
    handler = logging.FileHandler('security_audit.log', encoding='utf-8')
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - IP: %(ip)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)


def log_failed_login(username, ip_address):
    """Logs a failed login attempt with the corresponding username and IP."""
    logger.error("Failed login attempt for username: %s", username, extra={'ip': ip_address})