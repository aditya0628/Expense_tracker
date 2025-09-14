class Config:
    DEBUG = False
    TESTING = False
    SECRET_KEY = 'your_secret_key_here'
    MONGO_URI = 'your_mongo_uri_here'
    # Add other configuration variables as needed

class DevelopmentConfig(Config):
    DEBUG = True
    MONGO_URI = 'mongodb://localhost:27017/your_dev_db'

class TestingConfig(Config):
    TESTING = True
    MONGO_URI = 'mongodb://localhost:27017/your_test_db'

class ProductionConfig(Config):
    MONGO_URI = 'mongodb://localhost:27017/your_prod_db'

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig
}