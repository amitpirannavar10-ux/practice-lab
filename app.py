import re, time, secrets
from functools import wraps
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")
USERS, TOKENS, NEXT = {}, set(), [1]
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")
CREDS = ("admin", "Admin@123")


def add(n, e, a):
    u = {"id": NEXT[0], "name": n, "email": e, "age": a}
    USERS[NEXT[0]] = u
    NEXT[0] += 1
    return u


def seed():
    USERS.clear(); NEXT[0] = 1
    add("Alice Smith", "alice@example.com", 30)
    add("Bob Jones", "bob@example.com", 25)
    add("Carol White", "carol@example.com", 40)


seed()


def auth(f):
    @wraps(f)
    def w(*a, **k):
        h = request.headers.get("Authorization", "")
        if not h.startswith("Bearer ") or h[7:] not in TOKENS:
            return jsonify(error="Unauthorized"), 401
        return f(*a, **k)
    return w


def validate(d, partial=False):
    if not isinstance(d, dict):
        return ["Body must be a JSON object"]
    errs = []
    if not partial or "name" in d:
        n = d.get("name")
        if not isinstance(n, str) or not 2 <= len(n.strip()) <= 30:
            errs.append("name must be 2-30 characters")
    if not partial or "email" in d:
        if not isinstance(d.get("email"), str) or not EMAIL.match(d["email"]):
            errs.append("email is invalid")
    if not partial or "age" in d:
        a = d.get("age")
        if not isinstance(a, int) or isinstance(a, bool) or not 18 <= a <= 60:
            errs.append("age must be an integer 18-60")
    return errs


def dup(email, skip=None):
    return any(u["email"].lower() == email.lower() and u["id"] != skip for u in USERS.values())


@app.get("/")
def home():
    return send_from_directory("static", "index.html")


@app.get("/popup")
def popup():
    return "<h1 id='popup-title'>Popup Page</h1><p>Opened in a new tab</p>"


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.post("/api/login")
def login():
    d = request.get_json(silent=True) or {}
    if not d.get("username") or not d.get("password"):
        return jsonify(error="username and password required"), 400
    if (d["username"], d["password"]) != CREDS:
        return jsonify(error="Invalid credentials"), 401
    t = secrets.token_hex(16)
    TOKENS.add(t)
    return jsonify(token=t)


@app.get("/api/users")
def list_users():
    try:
        page, limit = int(request.args.get("page", 1)), int(request.args.get("limit", 10))
    except ValueError:
        return jsonify(error="page and limit must be integers"), 400
    if page < 1 or not 1 <= limit <= 100:
        return jsonify(error="page>=1 and limit 1-100"), 400
    q = request.args.get("q", "").lower()
    items = [u for u in USERS.values() if q in u["name"].lower()]
    s = (page - 1) * limit
    return jsonify(total=len(items), page=page, limit=limit, data=items[s:s + limit])


@app.get("/api/users/<int:uid>")
def get_user(uid):
    u = USERS.get(uid)
    return (jsonify(u), 200) if u else (jsonify(error="User not found"), 404)


@app.post("/api/users")
@auth
def create_user():
    d = request.get_json(silent=True)
    errs = validate(d)
    if errs:
        return jsonify(errors=errs), 400
    if dup(d["email"]):
        return jsonify(error="Email already exists"), 409
    return jsonify(add(d["name"].strip(), d["email"], d["age"])), 201


@app.route("/api/users/<int:uid>", methods=["PUT", "PATCH"])
@auth
def update_user(uid):
    if uid not in USERS:
        return jsonify(error="User not found"), 404
    d = request.get_json(silent=True)
    errs = validate(d, partial=request.method == "PATCH")
    if errs:
        return jsonify(errors=errs), 400
    if "email" in d and dup(d["email"], uid):
        return jsonify(error="Email already exists"), 409
    USERS[uid].update({k: d[k] for k in ("name", "email", "age") if k in d})
    return jsonify(USERS[uid])


@app.delete("/api/users/<int:uid>")
@auth
def delete_user(uid):
    if USERS.pop(uid, None) is None:
        return jsonify(error="User not found"), 404
    return "", 204


@app.get("/api/delay/<int:sec>")
def delay(sec):
    if sec > 5:
        return jsonify(error="max 5 seconds"), 400
    time.sleep(sec)
    return jsonify(waited=sec)


@app.get("/api/status/<int:code>")
def status(code):
    return jsonify(code=code), code if 200 <= code < 600 else 400


@app.post("/api/reset")
def reset():
    seed(); TOKENS.clear()
    return jsonify(message="reset")


if __name__ == "__main__":
    app.run(port=5001, debug=False)
