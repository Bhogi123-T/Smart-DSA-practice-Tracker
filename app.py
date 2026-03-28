from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_login import (LoginManager, UserMixin, login_user, logout_user,
                         login_required, current_user)
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3, random
from datetime import datetime, timedelta
from collections import defaultdict

app = Flask(__name__)
app.secret_key = "dsa_tracker_super_secret_2024"

# ── Flask-Login setup ──────────────────────────────────
login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access DSA Tracker."
login_manager.login_message_category = "info"

DB_PATH = "dsa_tracker.db"

# ──────────────────────────────────────────────
#  DATABASE
# ──────────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT NOT NULL UNIQUE,
            email       TEXT NOT NULL UNIQUE,
            password    TEXT NOT NULL,
            created_at  TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS problems (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            title       TEXT NOT NULL,
            topic       TEXT NOT NULL,
            difficulty  TEXT NOT NULL,
            time_taken  INTEGER NOT NULL,
            platform    TEXT DEFAULT 'LeetCode',
            notes       TEXT DEFAULT '',
            solved_at   TEXT NOT NULL,
            status      TEXT DEFAULT 'solved',
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)
    conn.commit()
    conn.close()

# ── User model ─────────────────────────────────
class User(UserMixin):
    def __init__(self, id, username, email):
        self.id       = id
        self.username = username
        self.email    = email

@login_manager.user_loader
def load_user(user_id):
    conn = get_db()
    row = conn.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
    conn.close()
    if row:
        return User(row["id"], row["username"], row["email"])
    return None

# ──────────────────────────────────────────────
#  AI SUGGESTION ENGINE
# ──────────────────────────────────────────────
PROBLEM_BANK = {
    "Arrays": {
        "Easy":   ["Two Sum","Best Time to Buy Stock","Contains Duplicate","Single Number","Move Zeroes","Missing Number","Maximum Subarray"],
        "Medium": ["Product of Array Except Self","3Sum","Container With Most Water","Rotate Array","Find Minimum in Rotated Sorted Array","Subarray Sum Equals K"],
        "Hard":   ["Trapping Rain Water","First Missing Positive","Sliding Window Maximum","Median of Two Sorted Arrays"]
    },
    "Strings": {
        "Easy":   ["Valid Palindrome","Reverse String","Valid Anagram","First Unique Character","Longest Common Prefix"],
        "Medium": ["Longest Substring Without Repeating","Group Anagrams","Longest Palindromic Substring","String to Integer atoi","Zigzag Conversion"],
        "Hard":   ["Minimum Window Substring","Regular Expression Matching","Wildcard Matching","Edit Distance"]
    },
    "Trees": {
        "Easy":   ["Maximum Depth of Binary Tree","Symmetric Tree","Path Sum","Invert Binary Tree","Same Tree"],
        "Medium": ["Binary Tree Inorder Traversal","Validate BST","Binary Tree Level Order Traversal","Lowest Common Ancestor BST","Construct Binary Tree from Preorder & Inorder"],
        "Hard":   ["Binary Tree Maximum Path Sum","Serialize and Deserialize Binary Tree","Recover Binary Search Tree"]
    },
    "Graphs": {
        "Easy":   ["Find if Path Exists","Number of Islands (BFS)","Flood Fill"],
        "Medium": ["Number of Islands","Clone Graph","Course Schedule","Pacific Atlantic Water Flow","Rotting Oranges"],
        "Hard":   ["Word Ladder","Alien Dictionary","Graph Valid Tree","Critical Connections"]
    },
    "Dynamic Programming": {
        "Easy":   ["Climbing Stairs","House Robber","Fibonacci Number","Min Cost Climbing Stairs"],
        "Medium": ["Coin Change","Longest Increasing Subsequence","Unique Paths","Word Break","Jump Game","Partition Equal Subset Sum"],
        "Hard":   ["Edit Distance","Burst Balloons","Regular Expression Matching","Interleaving String"]
    },
    "Linked Lists": {
        "Easy":   ["Reverse Linked List","Merge Two Sorted Lists","Linked List Cycle","Middle of Linked List"],
        "Medium": ["Add Two Numbers","Remove Nth Node From End","Reorder List","LRU Cache"],
        "Hard":   ["Merge k Sorted Lists","Reverse Nodes in k-Group","Copy List with Random Pointer"]
    },
    "Binary Search": {
        "Easy":   ["Binary Search","First Bad Version","Sqrt(x)","Search Insert Position"],
        "Medium": ["Search in Rotated Sorted Array","Find First and Last Position","Koko Eating Bananas","Time Based Key-Value Store"],
        "Hard":   ["Median of Two Sorted Arrays","Split Array Largest Sum","Find in Mountain Array"]
    },
    "Stacks & Queues": {
        "Easy":   ["Valid Parentheses","Min Stack","Implement Queue Using Stacks"],
        "Medium": ["Daily Temperatures","Evaluate Reverse Polish Notation","Decode String","Asteroid Collision"],
        "Hard":   ["Largest Rectangle in Histogram","Maximal Rectangle","Sliding Window Maximum"]
    },
    "Recursion & Backtracking": {
        "Easy":   ["Power of Two","Power of Three"],
        "Medium": ["Subsets","Permutations","Combination Sum","Word Search","Letter Combinations of Phone Number"],
        "Hard":   ["N-Queens","Sudoku Solver","Palindrome Partitioning"]
    },
    "Heaps": {
        "Easy":   ["Kth Largest Element in Stream"],
        "Medium": ["Kth Largest Element in Array","Task Scheduler","Find Median from Data Stream"],
        "Hard":   ["Find Median from Data Stream","Merge k Sorted Lists","Smallest Range Covering Elements"]
    }
}

PROBLEM_URLS = {
    "Two Sum": "https://leetcode.com/problems/two-sum/",
    "Best Time to Buy Stock": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/",
    "Climbing Stairs": "https://leetcode.com/problems/climbing-stairs/",
    "Coin Change": "https://leetcode.com/problems/coin-change/",
    "Reverse Linked List": "https://leetcode.com/problems/reverse-linked-list/",
    "Binary Search": "https://leetcode.com/problems/binary-search/",
    "Number of Islands": "https://leetcode.com/problems/number-of-islands/",
    "Valid Parentheses": "https://leetcode.com/problems/valid-parentheses/",
}

DIFFICULTY_ORDER = {"Easy": 1, "Medium": 2, "Hard": 3}
NEXT_DIFFICULTY  = {"Easy": "Medium", "Medium": "Hard", "Hard": "Hard"}

def generate_suggestions(solved_problems):
    if not solved_problems:
        suggestions = []
        for topic in ["Arrays", "Strings", "Linked Lists"]:
            prob = random.choice(PROBLEM_BANK[topic]["Easy"])
            suggestions.append({
                "title": prob, "topic": topic, "difficulty": "Easy",
                "url": PROBLEM_URLS.get(prob, f"https://leetcode.com/search/?q={prob.replace(' ','+')}"),
                "reason": f"Great starting point for {topic}!"
            })
        return suggestions

    topic_stats  = defaultdict(lambda: {"count": 0, "avg_time": 0, "difficulties": []})
    solved_titles = set()

    for p in solved_problems:
        t = p["topic"]
        topic_stats[t]["count"] += 1
        topic_stats[t]["avg_time"] += p["time_taken"]
        topic_stats[t]["difficulties"].append(p["difficulty"])
        solved_titles.add(p["title"].lower())

    for t in topic_stats:
        n = topic_stats[t]["count"]
        topic_stats[t]["avg_time"] = topic_stats[t]["avg_time"] // max(n, 1)

    suggestions   = []
    all_topics    = list(PROBLEM_BANK.keys())
    unsolved_topics = [t for t in all_topics if t not in topic_stats]
    if unsolved_topics:
        topic = random.choice(unsolved_topics)
        prob  = random.choice(PROBLEM_BANK[topic]["Easy"])
        suggestions.append({
            "title": prob, "topic": topic, "difficulty": "Easy",
            "url": PROBLEM_URLS.get(prob, f"https://leetcode.com/search/?q={prob.replace(' ','+')}"),
            "reason": f"You haven't explored {topic} yet — start here!"
        })

    strong_topics = sorted(topic_stats.keys(), key=lambda t: topic_stats[t]["count"], reverse=True)[:3]
    for topic in strong_topics:
        diffs     = topic_stats[topic]["difficulties"]
        last_diff = max(diffs, key=lambda d: DIFFICULTY_ORDER.get(d, 1))
        next_diff = NEXT_DIFFICULTY.get(last_diff, "Medium")
        bank      = PROBLEM_BANK.get(topic, {}).get(next_diff, [])
        candidates = [p for p in bank if p.lower() not in solved_titles]
        if candidates:
            prob = random.choice(candidates)
            suggestions.append({
                "title": prob, "topic": topic, "difficulty": next_diff,
                "url": PROBLEM_URLS.get(prob, f"https://leetcode.com/search/?q={prob.replace(' ','+')}"),
                "reason": f"You're strong in {topic} — time for a {next_diff} challenge!"
            })
        if len(suggestions) >= 5:
            break

    for topic, stats in topic_stats.items():
        if stats["avg_time"] > 40 and len(suggestions) < 5:
            bank = PROBLEM_BANK.get(topic, {}).get("Easy", [])
            candidates = [p for p in bank if p.lower() not in solved_titles]
            if candidates:
                prob = random.choice(candidates)
                suggestions.append({
                    "title": prob, "topic": topic, "difficulty": "Easy",
                    "url": PROBLEM_URLS.get(prob, f"https://leetcode.com/search/?q={prob.replace(' ','+')}"),
                    "reason": f"Your {topic} speed is slow — practice this Easy to build confidence!"
                })

    seen, unique = set(), []
    for s in suggestions:
        if s["title"] not in seen:
            seen.add(s["title"])
            unique.append(s)
    return unique[:6]


# ══════════════════════════════════════════════════════
#  PUBLIC ROUTES
# ══════════════════════════════════════════════════════
@app.route("/")
def landing():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    return render_template("landing.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    error = None
    if request.method == "POST":
        username = request.form["username"].strip()
        email    = request.form["email"].strip().lower()
        password = request.form["password"]
        confirm  = request.form["confirm"]

        if not username or not email or not password:
            error = "All fields are required."
        elif len(password) < 6:
            error = "Password must be at least 6 characters."
        elif password != confirm:
            error = "Passwords do not match."
        else:
            conn = get_db()
            existing = conn.execute(
                "SELECT id FROM users WHERE username=? OR email=?", (username, email)
            ).fetchone()
            if existing:
                error = "Username or email already taken."
                conn.close()
            else:
                pw_hash = generate_password_hash(password)
                conn.execute(
                    "INSERT INTO users (username,email,password,created_at) VALUES (?,?,?,?)",
                    (username, email, pw_hash, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
                )
                conn.commit()
                row = conn.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
                conn.close()
                user = User(row["id"], row["username"], row["email"])
                login_user(user)
                flash("Welcome to DSA Tracker! 🎉", "success")
                return redirect(url_for("dashboard"))

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET","POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    error = None
    if request.method == "POST":
        identifier = request.form["identifier"].strip()
        password   = request.form["password"]
        conn = get_db()
        row  = conn.execute(
            "SELECT * FROM users WHERE username=? OR email=?", (identifier, identifier.lower())
        ).fetchone()
        conn.close()
        if row and check_password_hash(row["password"], password):
            user = User(row["id"], row["username"], row["email"])
            login_user(user, remember=request.form.get("remember"))
            next_page = request.args.get("next")
            return redirect(next_page or url_for("dashboard"))
        else:
            error = "Invalid username/email or password."
    return render_template("login.html", error=error)

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("landing"))


# ══════════════════════════════════════════════════════
#  PROTECTED ROUTES
# ══════════════════════════════════════════════════════
@app.route("/dashboard")
@login_required
def dashboard():
    conn     = get_db()
    uid      = current_user.id
    problems = conn.execute(
        "SELECT * FROM problems WHERE user_id=? ORDER BY solved_at DESC LIMIT 5", (uid,)
    ).fetchall()
    total = conn.execute("SELECT COUNT(*) FROM problems WHERE user_id=?", (uid,)).fetchone()[0]
    conn.close()
    return render_template("index.html", recent=problems, total=total)

@app.route("/log", methods=["GET","POST"])
@login_required
def log_problem():
    if request.method == "POST":
        data = request.form
        conn = get_db()
        conn.execute(
            "INSERT INTO problems (user_id,title,topic,difficulty,time_taken,platform,notes,solved_at) VALUES (?,?,?,?,?,?,?,?)",
            (current_user.id, data["title"], data["topic"], data["difficulty"],
             int(data["time_taken"]), data.get("platform","LeetCode"),
             data.get("notes",""), datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        conn.commit()
        conn.close()
        return redirect(url_for("problems"))
    return render_template("log.html", topics=list(PROBLEM_BANK.keys()))

@app.route("/problems")
@login_required
def problems():
    uid        = current_user.id
    topic      = request.args.get("topic","")
    difficulty = request.args.get("difficulty","")
    search     = request.args.get("search","")

    query  = "SELECT * FROM problems WHERE user_id=?"
    params = [uid]
    if topic:      query += " AND topic=?";        params.append(topic)
    if difficulty: query += " AND difficulty=?";   params.append(difficulty)
    if search:     query += " AND title LIKE ?";   params.append(f"%{search}%")
    query += " ORDER BY solved_at DESC"

    conn = get_db()
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return render_template("problems.html", problems=rows, topics=list(PROBLEM_BANK.keys()),
                           sel_topic=topic, sel_diff=difficulty, search=search)

@app.route("/delete/<int:pid>", methods=["POST"])
@login_required
def delete_problem(pid):
    conn = get_db()
    conn.execute("DELETE FROM problems WHERE id=? AND user_id=?", (pid, current_user.id))
    conn.commit()
    conn.close()
    return redirect(url_for("problems"))

@app.route("/analytics")
@login_required
def analytics():
    return render_template("analytics.html")

@app.route("/api/analytics")
@login_required
def api_analytics():
    conn = get_db()
    rows = [dict(r) for r in conn.execute(
        "SELECT * FROM problems WHERE user_id=?", (current_user.id,)
    ).fetchall()]
    conn.close()

    topic_counts = defaultdict(int)
    diff_counts  = defaultdict(int)
    daily_counts = defaultdict(int)
    topic_times  = defaultdict(list)
    week_counts  = defaultdict(int)

    for p in rows:
        topic_counts[p["topic"]] += 1
        diff_counts[p["difficulty"]] += 1
        daily_counts[p["solved_at"][:10]] += 1
        topic_times[p["topic"]].append(p["time_taken"])
        try:
            dt = datetime.strptime(p["solved_at"], "%Y-%m-%d %H:%M:%S")
            week_counts[dt.strftime("%A")] += 1
        except: pass

    avg_times = {t: round(sum(v)/len(v), 1) for t, v in topic_times.items()}
    dates     = sorted(daily_counts.keys())[-14:]

    streak = 0
    today  = datetime.now().date()
    for i in range(30):
        d = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        if d in daily_counts: streak += 1
        else: break

    return jsonify({
        "total": len(rows), "streak": streak,
        "avg_time": round(sum(p["time_taken"] for p in rows) / max(len(rows), 1), 1),
        "topic_labels": list(topic_counts.keys()),
        "topic_data":   list(topic_counts.values()),
        "diff_labels":  list(diff_counts.keys()),
        "diff_data":    list(diff_counts.values()),
        "daily_labels": dates,
        "daily_data":   [daily_counts[d] for d in dates],
        "avg_time_labels": list(avg_times.keys()),
        "avg_time_data":   list(avg_times.values()),
        "week_labels": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
        "week_data":   [week_counts.get(d,0) for d in ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]]
    })

@app.route("/suggest")
@login_required
def suggest():
    conn = get_db()
    rows = [dict(r) for r in conn.execute(
        "SELECT * FROM problems WHERE user_id=?", (current_user.id,)
    ).fetchall()]
    conn.close()
    suggestions = generate_suggestions(rows)
    return render_template("suggest.html", suggestions=suggestions, topics=list(PROBLEM_BANK.keys()))

@app.route("/api/suggest")
@login_required
def api_suggest():
    conn = get_db()
    rows = [dict(r) for r in conn.execute(
        "SELECT * FROM problems WHERE user_id=?", (current_user.id,)
    ).fetchall()]
    conn.close()
    return jsonify(generate_suggestions(rows))

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5050)
