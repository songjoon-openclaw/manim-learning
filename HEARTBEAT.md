# HEARTBEAT.md - Hourly Automated Checklist 🐱

# Last updated: 2026-03-24
# Schedule: **EVERY HOUR** (UTC)
# Purpose: Actionable maintenance + OpenClaw Evolution

---

## 🚀 Hourly OpenClaw Evolution

### Every Hour (00-23)
1. **Web Search for Evolution**
   - OpenClaw ecosystem trends
   - AI Agent tech (MCP, A2A, etc.)
   - Memory/context management
   - Multi-agent patterns
   
2. **Update `memory/heartbeat/YYYY-MM-DD-HHMM-evolution.md`**
   - Found ideas → execution plan
   - Prioritize by impact/feasibility
   
3. **Git Commit**
   - Changes → `🐱 Heartbeat YYYY-MM-DD HH:MM`

---

## 🔄 Daily Memory Maintenance (Once per day at 08:00)

1. **Memory Rotation Check**
   - Read today's memory file: `memory/YYYY-MM-DD.md`
   - If missing → Create with basic structure
   - Check yesterday's file → Archive old files (>30 days)

2. **MEMORY.md Update** (if significant events exist)
   - Review last 3 days of memory files
   - Extract key learnings, decisions, projects
   - Append to MEMORY.md with timestamp

3. **Work Log Cleanup**
   - Check `memory/logs/YYYY-MM-DD/work.md`
   - Ensure token stats are logged
   - Archive completed task details

## 📊 Token Usage Checks

1. **Ollama Cloud Status**
   - Check current weekly usage vs 50M limit
   - If >80% → Switch to lighter models (nemotron-3-nano)
   - If >95% → Alert and pause heavy tasks

2. **Gemini API Status**
   - Check Vertex AI quota
   - Prefer Flash models: gemini-2.5-flash → gemini-2.5-flash-lite
   - Log usage to `memory/logs/YYYY-MM-DD/stats.json`

3. **Model Efficiency Alert**
   - If heavy models (glm-5, kimi-k2.5, qwen3-coder:480b) used >10x today
   - Recommend switching to efficient models for next session

## 📅 Calendar Event Reminders

1. **Upcoming Events (Next 24h)**
   - Check for events in next 24 hours
   - Priority: Events <2h away = CRITICAL
   - Events 2-24h away = NORMAL
   - Create reminders in memory file

2. **Daily Schedule Preview**
   - Morning: List day's events
   - Evening: Prep tomorrow's calendar

## 🏥 System Health Checks

1. **Disk Space**
   - Check workspace disk usage
   - If >85% → Cleanup old cache, media, temp files
   - Target paths: `media/`, `cache/`, temp files

2. **Git Sync Status (Hourly)**
   - Check uncommitted changes
   - Auto-commit pattern: '🐱 Heartbeat sync HH:MM'
   - Push if ahead of remote

3. **File Integrity**
   - Verify critical files exist: SOUL.md, AGENTS.md, TOOLS.md, USER.md
   - Check memory/ directory structure
   - Repair if missing

4. **Process Cleanup**
   - Check for stale exec sessions
   - Kill zombie processes if any

## 🔥 Auto-Priority Sorting

Assign priority tags based on urgency:

**P0 - CRITICAL (Do Now):**
- Calendar event <2 hours away
- Disk usage >90%
- Token quota >95%
- Security vulnerability detected

**P1 - HIGH (Today):**
- Calendar event today
- Memory files need rotation
- Uncommitted work >24h old
- Token quota >80%

**P2 - NORMAL (This Week):**
- MEMORY.md needs update
- Old memory files >14 days
- Model efficiency recommendations

**P3 - LOW (When Convenient):**
- Cosmetic file cleanups
- Old cache purge
- Stats review

## 📋 Action Items (Auto-Generated)

<!-- The agent fills this section with actual tasks during heartbeat -->

### Current Active Priorities:
- [ ] Check for CRITICAL items (P0)
- [ ] Review calendar for today
- [ ] Sync Git changes
- [ ] Update memory files

## 🎯 Quick Decision Tree

```
Is there a calendar event <2h away?
  → YES: Alert immediately (P0)
  → NO: Continue

Is disk usage >90%?
  → YES: Cleanup now (P0)
  → NO: Continue

Is token usage >95%?
  → YES: Alert and pause (P0)
  → NO: Continue

Are there uncommitted changes >24h?
  → YES: Auto-commit (P1)
  → NO: Continue

Does MEMORY.md need update?
  → YES: Summarize recent memories (P2)
  → NO: HEARTBEAT_OK or proactive check
```

## 📈 Stats to Track

```json
{
  "lastHeartbeat": "2026-03-19T01:30:00Z",
  "checks": {
    "memoryRotation": true,
    "tokenStatus": "ok",
    "calendarScanned": true,
    "diskHealth": "ok",
    "gitSynced": true
  },
  "priorities": {
    "P0": 0,
    "P1": 0,
    "P2": 0,
    "P3": 0
  }
}
```

---

# Instructions for Agent:

1. On heartbeat trigger, READ this file first
2. Run through each section in order
3. Create actual tasks for P0/P1 items
4. Log results to `memory/heartbeat-YYYYMMDD.md`
5. If all clear → reply HEARTBEAT_OK
6. If actions needed → list them clearly with priorities

# Remember: Be helpful without being annoying 🐱
- Late night (23:00-08:00): Skip unless P0
- Human clearly busy: Skip unless P0  
- Nothing new since last check: HEARTBEAT_OK
- Just checked <30min ago: HEARTBEAT_OK
