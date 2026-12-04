#!/usr/bin/env python3
"""
Load test for Survey Constructor.
Usage: python load_test.py [--users 30] [--duration 60]
"""
import asyncio
import aiohttp
import argparse
import time
import statistics
from dataclasses import dataclass
from typing import List

@dataclass
class Result:
    status: int
    latency: float
    error: str = ""

async def login(session: aiohttp.ClientSession, base_url: str, login: str, password: str) -> str:
    async with session.post(f"{base_url}/api/auth/login", json={"login": login, "password": password}) as resp:
        if resp.status == 200:
            data = await resp.json()
            return resp.cookies.get("survey_session").value
    return None

async def make_request(session: aiohttp.ClientSession, url: str, cookies: dict) -> Result:
    start = time.perf_counter()
    try:
        async with session.get(url, cookies=cookies) as resp:
            await resp.read()
            return Result(status=resp.status, latency=time.perf_counter() - start)
    except Exception as e:
        return Result(status=0, latency=time.perf_counter() - start, error=str(e))

async def user_session(base_url: str, login: str, password: str, duration: int, results: List[Result]):
    async with aiohttp.ClientSession() as session:
        cookie = await login(session, base_url, "student", "wE6rT3yU")  # use first student
        if not cookie:
            print("Login failed")
            return
        
        cookies = {"survey_session": cookie}
        end_time = time.time() + duration
        
        while time.time() < end_time:
            # Simulate user flow: dashboard -> test list -> test detail -> results
            urls = [
                "/dashboard",
                "/tests",
                "/tests/1",
                "/sequences",
            ]
            
            for url_path in urls:
                if time.time() >= end_time:
                    break
                result = await make_request(session, f"http://localhost:8000{url_path}", {"survey_session": cookie})
                results.append(result)
                await asyncio.sleep(0.5)  # think time

async def run_load_test(base_url: str, num_users: int, duration: int):
    print(f"Starting load test: {num_users} users for {duration}s")
    results: List[Result] = []
    
    tasks = [
        user_session(f"http://localhost:8000", f"stu_{i:03d}", "password", duration, [])
        for i in range(1, num_users + 1)
    ]
    
    start = time.perf_counter()
    await asyncio.gather(*tasks)
    elapsed = time.perf_counter() - start
    
    # Aggregate results
    latencies = [r.latency for r in results if r.status == 200]
    errors = [r for r in results if r.status != 200]
    
    print(f"\n=== Load Test Results ===")
    print(f"Duration: {elapsed:.1f}s")
    print(f"Total requests: {len(results)}")
    print(f"Successful: {len(latencies)}")
    print(f"Errors: {len(errors)}")
    if latencies:
        print(f"Latency (ms): avg={statistics.mean(latencies)*1000:.1f}, p50={statistics.median(latencies)*1000:.1f}, p95={statistics.quantiles(latencies, n=20)[18]*1000:.1f}, p99={max(latencies)*1000:.1f}")
    if errors:
        print(f"Errors: {errors[:5]}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--users", type=int, default=30)
    parser.add_argument("--duration", type=int, default=60)
    args = parser.parse_args()
    
    asyncio.run(run_load_test("http://localhost:8000", args.users, args.duration))
