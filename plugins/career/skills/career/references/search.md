# Search

Search finds roles, checks that they are real and open, scores them and keeps one honest record. Boards only point to roles.

## CAREER-SOURCE — boards are leads; the employer's posting is the source

- When: any search on job boards, aggregators, network job pages or employer sites.
- Do: treat every board or aggregator hit as a lead, and confirm it on the employer's own careers page or applicant tracking system (for example Greenhouse, Lever, Ashby or Workable) before listing it. Drop agency reposts and listings you cannot trace to an employer page, and say so. Record the employer's canonical posting link with tracking parameters removed. When a board needs a login, the user signs in; the agent may reuse that browser session only with permission and never stores credentials.
- Why: boards keep closed, duplicated and fake listings; the employer page is what an application goes to.
- Coverage: end each search with what was not covered, by name: boards behind a login, sites that block automated reading, pages behind a bot check, and applicant tracking systems the search did not query. A gap stays visible; never present a partial search as complete.

## CAREER-FRESH — open, dated and current

- When: before a role enters the list, and again just before applying.
- Do: record the posted date and the date you checked. A page that returns not-found, says closed, or has no apply button is closed. No date shown means "date unknown", not new. A posting older than the user's threshold (ask; for example 30 days) or one that was reposted gets a "may be stale, confirm" flag. If the same role appears with two locations or two dates, flag it instead of picking one.
- Why: stale and closed postings waste applications, and an undated posting is often old.

## CAREER-SCORE — scored against the profile, with reasons and gaps

- When: after verifying, before showing roles to the user.
- Do: apply hard filters from `CAREER-PREFS` first, and list dropped roles separately with their reason (needs a language level above the user's, excluded employer, below the salary floor). Score the rest on a scale the user agreed, for example 1 to 5, from the weighted wishes. For each role give the score, two or three reasons, and the gaps against the posting. A role outside the stated levels or families is a level change: flag it and wait for the user's yes before applying. Do not drop a role silently.
- Why: a score without reasons cannot be checked, and silent filtering hides choices the user may want.

## CAREER-DEDUP — check the tracker twice

- When: before presenting a list, and again right before each application.
- Do: match on employer, role title and location, after normalizing case and punctuation. Already applied: move the role to an "already handled" list. Same employer with a clearly different role: allowed, flagged with the earlier application. Earlier skipped and still open: flag it for the user. If the employer's site says "already applied", stop; do not work around it. Re-check right before applying, because another session or agent may have applied since. One agent applies from one tracker at a time.
- Why: duplicate applications look careless to a recruiter, and some systems reject or flag them.

## CAREER-TRACKER — one durable tracker, honest counts

- When: from the first search to the last follow-up.
- Do: keep one tracker in a durable place the user approves (for example a document or spreadsheet), never only in a temporary folder or a session. One row per role: employer, role, canonical link, source, posted date, checked date, score, status, reason, a short summary of answers given (no secrets or identity numbers), documents sent, and follow-up date. Use fixed statuses: found, verified, dropped (reason), skipped (reason), prefilled, waiting on user, submitted, closed, rejected, interview, offer. Update after each batch, not at the end. Count as submitted only rows with a seen confirmation; report "waiting on user" and "skipped" counts separately.
- Why: a log in a temporary folder can be wiped, a stale tracker misleads, and a loose count overstates progress.
