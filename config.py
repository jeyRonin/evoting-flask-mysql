class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:password@localhost/evoting_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "change_this_secret_key_in_production"
