from flask import Flask 
from .extensions import db

from .config import DevelopmentConfig, TestingConfig, ProductionConfig, Config


def create_app(config_name="development"):
    from .extensions import db, migrate

    app = Flask(__name__)
    if config_name == "development":
        app.config.from_object(DevelopmentConfig)
    elif config_name == "testing":
        app.config.from_object(TestingConfig)
    elif config_name == "production":
        app.config.from_object(ProductionConfig)
    else:
        print("Unknown config, using base config")
        app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)
    print("create_app called with config_name", config_name)

    with app.app_context():
        from .extensions import db
        from the_world.models import Users
        from werkzeug.security import check_password_hash
        import jwt

        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6InBsYXllciIsImV4cCI6MTc5NDkxMjM0NH0.EW1hj-OEPCFj4GebygzozgbW9LYG8tVsO3ie_NS3e2Y"
        decode = jwt.decode(token, options={"verify_signature": False})
        print(decode)
        
        print("DB URL:", db.engine.url)

    

    from .routes.characters import characters_bp
    from .routes.health import health_bp
    from .routes.user import user_bp

    @app.errorhandler(404)
    def not_found_error(error):
        return {"error": "Resource not found"}, 404
    @app.errorhandler(500)
    def internal_error(error):  
        return {"error": "Internal server error"}, 500
    @app.errorhandler(400)
    def bad_request_error(error):   
        return {"error": "Bad request"}, 400
    @app.errorhandler(401)
    def unauthorized_error(error):
        return {"error": "Unauthorized"}, 401   
    @app.errorhandler(403)
    def forbidden_error(error):
        return {"error": "Forbidden"}, 403  
    @app.errorhandler(405)
    def method_not_allowed_error(error):
        return {"error": "Method not allowed"}, 405

    print("Registering health_bp")
    app.register_blueprint(health_bp)
    app.register_blueprint(characters_bp)
    app.register_blueprint(user_bp)
    

    print("Effective DB URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    

    return app