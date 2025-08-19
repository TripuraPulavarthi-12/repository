<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Login</title>
  <style>
    :root{
      --bg:#0f172a;          /* slate-900 */
      --panel:#111827;       /* gray-900 */
      --panel-2:#0b1220;     /* darker */
      --text:#e5e7eb;        /* gray-200 */
      --muted:#9ca3af;       /* gray-400 */
      --accent:#6366f1;      /* indigo-500 */
      --accent-2:#818cf8;    /* indigo-400 */
      --danger:#ef4444;      /* red-500 */
      --ring: rgba(99,102,241,0.5);
    }
    *{box-sizing:border-box}
    html,body{height:100%}
    body{
      margin:0; font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, Noto Sans, 'Helvetica Neue', Arial, sans-serif;
      background: radial-gradient(1200px 600px at 80% -10%, rgba(99,102,241,0.25), transparent),
                  radial-gradient(800px 400px at -10% 110%, rgba(56,189,248,0.18), transparent),
                  var(--bg);
      color:var(--text);
      display:grid; place-items:center;
    }
    .card{
      width:100%; max-width: 420px;
      background: linear-gradient( to bottom right, var(--panel), var(--panel-2));
      border:1px solid rgba(255,255,255,0.06);
      border-radius: 20px; 
      padding: 28px; 
      box-shadow: 0 20px 60px rgba(0,0,0,0.45), inset 0 0 0 1px rgba(255,255,255,0.02);
      backdrop-filter: blur(6px);
      animation: pop 0.4s ease-out both;
    }
    @keyframes pop{from{transform: translateY(8px); opacity:0} to{transform:none; opacity:1}}
    .brand{display:flex; align-items:center; gap:12px; margin-bottom: 14px}
    .logo{height:40px; width:40px; border-radius:12px; background: linear-gradient(135deg, var(--accent), var(--accent-2)); display:grid; place-items:center; font-weight:700;}
    .brand h1{font-size: 1.25rem; margin:0}
    p.sub{margin:0 0 18px; color:var(--muted); font-size:0.95rem}

    form{display:grid; gap:14px}
    label{display:block; font-size:0.9rem; color:var(--muted); margin: 4px 0}
    .field{position:relative}
    input[type="email"], input[type="text"], input[type="password"]{
      width:100%;
      padding: 12px 14px; padding-right:40px;
      border-radius: 12px;
      border:1px solid rgba(148,163,184,0.25);
      background: rgba(2,6,23,0.45);
      color:var(--text);
      outline:none;
      transition: border-color .2s, box-shadow .2s;
    }
    input::placeholder{color:#94a3b8}
    input:focus{border-color: var(--accent); box-shadow: 0 0 0 4px var(--ring)}
    .toggle{
      position:absolute; right:10px; top:50%; transform: translateY(-50%);
      border:0; background:transparent; color:var(--muted); cursor:pointer; font-size:0.9rem;
    }

    .row{display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap}
    .row label.inline{display:flex; align-items:center; gap:8px; cursor:pointer; color:var(--muted)}

    .btn{
      display:inline-flex; align-items:center; justify-content:center; gap:8px;
      width:100%; padding:12px 16px; border:0; cursor:pointer; border-radius:12px;
      background: linear-gradient(135deg, var(--accent), var(--accent-2));
      color:white; font-weight:600; letter-spacing: .2px;
      box-shadow: 0 12px 24px rgba(99,102,241,.25);
      transition: transform .06s ease, filter .2s ease;
    }
    .btn:active{transform: translateY(1px)}
    .muted-link{color:var(--accent-2); text-decoration:none}
    .muted-link:hover{text-decoration:underline}

    .divider{display:flex; align-items:center; gap:10px; margin: 8px 0}
    .divider::before, .divider::after{content:""; height:1px; background: rgba(148,163,184,0.25); flex:1}
    .error{display:none; color: var(--danger); font-size: 0.9rem}

    .footer{margin-top:14px; text-align:center; color:var(--muted); font-size:.95rem}
  </style>
</head>
<body>
  <main class="card" role="main">
    <div class="brand" aria-hidden="true">
      <div class="logo">🔐</div>
      <h1>Welcome back</h1>
    </div>
    <p class="sub">Sign in to continue</p>

    <form id="login-form" action="#" method="post" novalidate>
      <div class="field">
        <label for="email">Email</label>
        <input id="email" name="email" type="email" placeholder="you@example.com" required />
      </div>

      <div class="field">
        <label for="password">Password</label>
        <input id="password" name="password" type="password" placeholder="••••••••" minlength="6" required />
        <button type="button" class="toggle" aria-label="Show password" id="togglePwd">Show</button>
      </div>

      <div class="row">
        <label class="inline">
          <input type="checkbox" name="remember" />
          Remember me
        </label>
        <a class="muted-link" href="#">Forgot password?</a>
      </div>

      <p class="error" id="errMsg">Please enter a valid email and a password of at least 6 characters.</p>

      <button class="btn" type="submit">Sign in</button>

      <div class="divider" aria-hidden="true"></div>
      <div class="footer">
        New here? <a class="muted-link" href="#">Create an account</a>
      </div>
    </form>
  </main>

  <script>
    // Show/Hide password
    const pwd = document.getElementById('password');
    const toggle = document.getElementById('togglePwd');
    toggle.addEventListener('click', () => {
      const isHidden = pwd.type === 'password';
      pwd.type = isHidden ? 'text' : 'password';
      toggle.textContent = isHidden ? 'Hide' : 'Show';
      toggle.setAttribute('aria-label', isHidden ? 'Hide password' : 'Show password');
    });

    // Lightweight client-side validation demo
    const form = document.getElementById('login-form');
    const err = document.getElementById('errMsg');
    form.addEventListener('submit', (e) => {
      const valid = form.checkValidity();
      if (!valid) {
        e.preventDefault();
        err.style.display = 'block';
      } else {
        err.style.display = 'none';
        // TODO: Replace with your real submit logic or remove to allow normal POST
        e.preventDefault();
        alert('Logged in! (demo)');
      }
    });
  </script>
</body>
</html>
