import pymysql
import os
from FlaskWebProject1.app import app
from flask import jsonify


@app.route("/db")
def db_test():
    """DB connectivity check — reuses the same pymysql used in app.py."""
    try:
        conn = pymysql.connect(
            host=os.environ.get("MYSQL_HOST", "mysql"),
            user=os.environ.get("MYSQL_USER", "root"),
            password=os.environ.get("MYSQL_PASSWORD", ""),
            database=os.environ.get("MYSQL_DB", "mysql"),
            connect_timeout=5,
        )
        with conn.cursor() as cursor:
            cursor.execute("SELECT NOW();")
            result = cursor.fetchone()
        conn.close()
        return jsonify(mysql_time=str(result[0]), status="connected")
    except Exception as e:
        return jsonify(error=str(e), status="MySQL not reachable"), 500
