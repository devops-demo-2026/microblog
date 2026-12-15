from flask import Blueprint, current_app
from app import db
from app.models import User

bp = Blueprint('health', __name__)


@bp.route('/healthz')
def healthz():
    try:
        if current_app.config['SECRET_KEY'] == 'you-will-never-guess':
            raise Exception('SECRET_KEY not set')
        db.session.scalar(db.select(User.id))
        web = current_app.test_client()
        for page in ['/auth/login', '/auth/register']:
            if web.get(page).status_code != 200:
                raise Exception(page + ' is broken')
    except Exception as error:
        current_app.logger.warning('Health check failed: %s', error)
        return 'FAIL', 503
    return 'OK', 200
