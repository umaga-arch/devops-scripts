import os
import logging
from devops_scripts.Config import Config
from devops_scripts.Database import Database
from devops_scripts.Deploy import Deploy

def main():
    # Setup logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s: %(levelname)s: %(message)s')

    # Load configuration
    config = Config()
    config.load()

    # Create database connection
    db = Database(config.get('database'))

    # Create deploy object
    deploy = Deploy(config)

    # Run deploy
    deploy.run(db)

if __name__ == '__main__':
    main()