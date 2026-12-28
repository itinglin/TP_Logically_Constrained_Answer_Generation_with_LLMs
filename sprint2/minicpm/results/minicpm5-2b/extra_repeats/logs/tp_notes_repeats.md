10:36 repeats agent started; read jobs, run_flawed.py, job1.sh, run_test_plan.py
10:40 wrote ~/tp_repeats/run_repeat.py (+jobR1.sh, jobR2.sh); dry run: command identical to t5_standard / x5_flawed except --output-dir
10:40 started job R1 and R2 detached, 3 workers each; registered in ~/tp_jobs.md
11:00 wrote ~/tp_repeats/repeats_tables.py (analysis; offline, reuses extras.py unchanged); check.sh for supervision
16:20 FOUND: laptop slept 11:00-13:59 and 13:59-16:15 (Power-Troubleshooter event); during wake-up the DNS was down (getaddrinfo failed / APIConnectionError) so cases died at once and burned attempts (R1: 8 cases with 2 attempts and no result, R2: 9). Not a model or code problem.
16:20 cause fixed operationally: own keep-awake process (~/tp_repeats/keepawake.ps1, pid in keepawake.pid; ablation agent also runs one). Network now OK (maki host reachable, 401 without key).
16:25 added --attempts option to run_repeat.py and ATTEMPTS env to jobR1.sh/jobR2.sh (the running drivers are unaffected; their bash wrappers were edited while running, so I will verify the end-of-run lines and rerun scoring myself). Plan: let the drivers finish; cases that lost both attempts to the sleep are then repeated with ATTEMPTS=4 (continues only missing cases).
18:10 FOUND 2nd cause: lid closed 16:47-17:56 (Kernel-Power: entering Modern Standby, Reason: Lid), after wake the DNS was down for minutes and cases died with 0 replies, burning attempts again. keep-awake cannot stop a lid close. Stopped my R1/R2 processes (stopjobs.ps1) to restart with a network gate + more attempts (operational only; protocol unchanged).
18:12 restarted R1 and R2 (driver now waits for DNS before every attempt, max 8 attempts per case, 3 workers; same command; cases with result are skipped)
20:06 3rd gap: lid closed ~18:38-20:02 (Modern Standby, Reason Lid). The network gate worked (new attempts only after wake; no attempts burned). I do NOT change the lid/power plan settings (user decision). R1 57/84, R2 56/84.
20:48 R1 and R2 finished: 84/84 results each, 0 failed, scored. Starting offline tables.
20:55 mistake: my regex edit of ~/tp_jobs.md overwrote the status line of job 4 (ablation); restored it to RUNNING with an explanatory note (job4.log has no 'score exit' yet). R1/R2 lines were already DONE (monitor).
