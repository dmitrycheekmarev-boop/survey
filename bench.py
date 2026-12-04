#!/usr/bin/env python3
"""Quick sync benchmark using TestClient - sequential"""
import os
import time
import statistics

os.environ['SECRET_KEY'] = 'dev-secret-key-for-local-development-only-change-in-production-32chars!!'
os.environ['SEED_DEFAULTS'] = 'true'
os.environ['SESSION_HTTPS_ONLY'] = 'false'

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def login(username, password):
    r = client.post('/api/auth/login', json={'login': username, 'password': password})
    print(f'  Login status: {r.status_code}')
    if r.status_code == 200:
        cookie = r.cookies.get('survey_session')
        print(f'  Cookie: {cookie[:50] if cookie else None}...')
        return cookie
    else:
        print(f'  Login failed: {r.status_code} - {r.json()}')
    return None

def run_user_flow(username, password, duration_sec):
    print(f'  run_user_flow called for {username} with duration {duration_sec}')
    cookie = login(username, 'X4nR2pL8' if username == 'methodist' else 'wE6rT3yU')
    print(f'  Login cookie: {cookie[:30] if cookie else None}...')
    if not cookie:
        return [(False, 0, "login failed")]
    
    cookies = {"survey_session": cookie}
    end_time = time.time() + duration_sec
    results = []
    
    urls = ["/dashboard", "/tests", "/sequences", "/statistics"]
    
    iteration = 0
    while time.time() < time.time() + duration_sec:
        for path in ["/dashboard", "/tests", "/sequences", "/statistics", "/student"]:
            if time.time() >= time.time() + duration_sec:
                break
            start = time.perf_counter()
            try:
                r = client.get(path, cookies={"survey_session": cookie})
                latency = (time.perf_counter() - start) * 1000
                print(f'  {path}: {r.status_code}, {latency:.1f}ms')
                results.append((r.status_code == 200, latency))
            except Exception as e:
                print(f'  {path}: ERROR {e}')
                results.append((False, (time.perf_counter() - start) * 1000))
            time.sleep(0.3)
    return results

def run_bench(num_users=10, duration=15):
    print(f"Starting benchmark: {num_users} users, {duration}s")
    
    users = [
        ('admin', 'aK7mP9xQ'),
        ('methodist', 'X4nR2pL8'),
    ] + [(f'stu_{i:03d}', 'wE6rT3yU') for i in range(1, num_users - 1)]
    
    all_results = []
    for user, pwd in users[:10]:
        print(f"Testing user: {user[0]}")
        results = run_user_flow(user[0], user[1], 5)
        print(f'  Results: {len(results)} requests')
        all_results.extend(results)
    
    latencies = [r[1] for r in all_results if r[0]]
    errors = [r for r in all_results if not r[0]]
    
    print(f"\n=== Benchmark Results ===")
    print(f"Total requests: {len(all_results)}")
    print(f"Successful: {len([r for r in all_results if r[0]])}")
    print(f"Errors: {len([r for r in all_results if not r[0]])}")
    if latencies:
        print(f"Latency (ms): avg={statistics.mean(latencies):.1f}, "
              f"p50={statistics.median(latencies):.1f}, "
              f"p95={statistics.quantiles(latencies, n=20)[18]:.1f}, "
              f"p99={max(latencies):.1f}")

if __name__ == "__main__":
    import time
    import statistics
    run_bench(num_users=10, duration=15)
