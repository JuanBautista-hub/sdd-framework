# Task Completion Rules

## Automatic Task Marking on Implementation Commit

When a feature implementation is **committed to master**, automatically mark related impl_tasks as `done`:

### Rule Pattern

```
Commit Message Pattern → Task ID → Status
```

### Implementation Rules

#### 1. Token Rotation Feature
**When:** Commit contains "Token rotation" OR "auth-token-rotation"  
**Then:** Mark ALL tasks in `impl_tasks` WHERE phase IN ('backend', 'frontend', 'android') AND title LIKE '%token%rotation%' AS `status='done'`

```sql
UPDATE impl_tasks 
SET status = 'done' 
WHERE phase IN ('backend', 'frontend', 'android') 
  AND (title LIKE '%Token%Rotation%' OR title LIKE '%token%rotation%')
  AND status != 'done';
```

#### 2. Auth Module Updates
**When:** Commit contains "auth" AND ("endpoint" OR "controller" OR "service")  
**Then:** Mark related auth tasks as `done`

```sql
UPDATE impl_tasks 
SET status = 'done' 
WHERE title LIKE '%auth%' 
  AND (title LIKE '%endpoint%' OR title LIKE '%controller%' OR title LIKE '%service%')
  AND status != 'done';
```

#### 3. Frontend Implementation
**When:** Commit contains "frontend" OR "pos-frontend"  
**Then:** Mark frontend phase tasks as `done`

```sql
UPDATE impl_tasks 
SET status = 'done' 
WHERE phase = 'frontend' 
  AND status != 'done';
```

#### 4. Android Implementation
**When:** Commit contains "Android" OR "pOSAndroid" OR "Kotlin"  
**Then:** Mark Android phase tasks as `done`

```sql
UPDATE impl_tasks 
SET status = 'done' 
WHERE phase = 'android' 
  AND status != 'done';
```

---

## Agent Workflow

### When completing a feature:

1. **Implement** across all affected platforms
2. **Build** to verify all compile
3. **Commit** with meaningful message including feature name
4. **Mark tasks** using SQL rule pattern above
5. **Link** commit SHA to proposal/stable spec

### Example: Token Rotation Feature

```bash
# Step 1: Implement
# (backend, frontend, android changes)

# Step 2: Verify builds
npm run build                    # Backend
cd pos-frontend && npm run build # Frontend  
cd pOSAndroid && ./gradlew build # Android

# Step 3: Commit
git commit -m "Token rotation: backend + frontend + android"

# Step 4: Mark tasks in SQL
UPDATE impl_tasks 
SET status = 'done' 
WHERE title LIKE '%Token%Rotation%' 
  AND status != 'done';

# Step 5: Update spec metadata
# (update proposal + stable spec with commit SHA)
```

---

## Task Status Definitions

- `pending`: Not started, waiting for approval or dependencies
- `in_progress`: Currently being worked on
- `done`: Completed and tested (all builds passing)
- `blocked`: Cannot proceed (document blocker in description)

---

## Traceability Chain

```
Proposal (pending → approved)
    ↓
Tasks (pending → in_progress → done)
    ↓
impl_tasks (pending → done) [AUTO-MARKED]
    ↓
Stable Spec (approved-specification → verified-and-deployed)
    ↓
Commit SHA (linked to all above)
```

