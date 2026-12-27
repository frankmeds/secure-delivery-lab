# ABOUTME: Small Flask service: returns the owner of a service.
# ABOUTME: Gives CodeQL a real path from an HTTP request to a database query.
from flask import Flask, Response, jsonify, request

from store import connect, owner_of

app = Flask(__name__)
database = connect()


@app.get("/owner")
def owner() -> tuple[Response, int]:
    found = owner_of(database, request.args.get("service", ""))
    if found is None:
        return jsonify(error="unknown service"), 404
    return jsonify(owner=found), 200
