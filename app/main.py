import logging
import json
import time
import random
import sys
 
class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            'timestamp': self.formatTime(record, '%Y-%m-%dT%H:%M:%SZ'),
            'level': record.levelname,
            'service': 'demo-app',
            'message': record.getMessage(),
        }
        if record.exc_info:
            log_record['exception'] = self.formatException(record.exc_info)
        return json.dumps(log_record)
 
logger = logging.getLogger('app')
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
logger.addHandler(handler)
 
USERS = ['alice', 'bob', 'charlie', 'diana']
ACTIONS = ['login', 'logout', 'view_profile', 'update_settings', 'purchase']
 
if __name__ == '__main__':
    logger.info('Application started')
    counter = 0
    while True:
        counter += 1
        user = random.choice(USERS)
        action = random.choice(ACTIONS)
 
        if random.random() < 0.15:
            logger.error(f'Failed to process action {action} for user {user}')
        elif random.random() < 0.3:
            logger.warning(f'Slow response for user {user}')
        else:
            logger.info(f'User {user} performed {action} (event #{counter})')
 
        time.sleep(5)
