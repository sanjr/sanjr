<?php
/* Site search shared by /search/, the live search panel and the MCP server (/mcp) for AI agents. */

/** Run every search for one LIKE pattern list (all words must match somewhere in the row). */
function site_search(array $words, int $lim): array
{
    $pdo = db();
    $cond = function (array $cols) use ($words): array {
        $parts = []; $args = [];
        foreach ($words as $w) {
            $parts[] = '(' . implode(' OR ', array_map(fn($c) => "$c LIKE ?", $cols)) . ')';
            foreach ($cols as $c) $args[] = '%' . $w . '%';
        }
        return [implode(' AND ', $parts), $args];
    };
    $r = ['trades' => [], 'tests' => [], 'syllabus' => [], 'jobs' => [], 'pages' => []];
    [$w, $a] = $cond(['name', 'full_name', 'short_desc', 'sector']);
    $st = $pdo->prepare("SELECT * FROM trades WHERE status = 'published' AND $w ORDER BY sort_order LIMIT $lim");
    $st->execute($a); $r['trades'] = $st->fetchAll();
    // Trades whose content items match (e.g. "MS Word" inside COPA mock tests)
    [$w, $a] = $cond(['i.title', 'i.subtitle']);
    $st = $pdo->prepare("SELECT DISTINCT t.* FROM trades t JOIN trade_items i ON i.trade_id = t.id WHERE t.status = 'published' AND $w LIMIT $lim");
    $st->execute($a);
    foreach ($st as $t) if (!in_array($t['id'], array_column($r['trades'], 'id'))) $r['trades'][] = $t;
    [$w, $a] = $cond(['c.title', 't.name', 'c.description']);
    $st = $pdo->prepare("SELECT c.*, t.name AS tname, t.duration AS tdur FROM cbt_tests c LEFT JOIN trades t ON t.id = c.trade_id WHERE c.status = 'published' AND $w ORDER BY c.created_at DESC LIMIT $lim");
    $st->execute($a); $r['tests'] = $st->fetchAll();
    [$w, $a] = $cond(['trade_name', 'sector', 'details']);
    $st = $pdo->prepare("SELECT * FROM syllabi WHERE status = 'published' AND $w ORDER BY is_featured DESC, sort_order, trade_name LIMIT $lim");
    $st->execute($a); $r['syllabus'] = $st->fetchAll();
    [$w, $a] = $cond(['j.title', 'j.company', 'e.name', 'j.trades', 'j.location']);
    $st = $pdo->prepare('SELECT j.*, e.name AS emp_name, e.short_name, e.logo AS emp_logo, e.color AS emp_color FROM jobs j LEFT JOIN employers e ON e.id = j.employer_id
        WHERE ' . job_active_sql() . " AND $w ORDER BY j.posted_at DESC LIMIT $lim");
    $st->execute($a); $r['jobs'] = $st->fetchAll();
    [$w, $a] = $cond(['title', 'content']);
    $st = $pdo->prepare("SELECT * FROM pages WHERE status = 'published' AND $w ORDER BY updated_at DESC LIMIT $lim");
    $st->execute($a); $r['pages'] = $st->fetchAll();
    return $r;
}
/** Search the whole site for what a visitor typed. Returns [results by group, found only by single words?, wanted groups]. */
function site_search_run(string $q, int $lim): array
{
    $count = fn(array $r) => array_sum(array_map('count', $r));
    $res = ['trades' => [], 'tests' => [], 'syllabus' => [], 'jobs' => [], 'pages' => []];
    $broad = false; $want = [];
    if (mb_strlen($q) < 2) return [$res, $broad, $want];
    $words = array_values(array_filter(preg_split('/\s+/u', mb_strtolower($q)), fn($w) => mb_strlen($w) >= 2)) ?: [$q];
    // Words like "syllabus" or "mock test" say what kind of result is wanted, not what to match
    $intent = ['syllabus' => 'syllabus', 'curriculum' => 'syllabus', 'mock' => 'tests', 'test' => 'tests', 'tests' => 'tests', 'cbt' => 'tests',
        'job' => 'jobs', 'jobs' => 'jobs', 'vacancy' => 'jobs', 'recruitment' => 'jobs', 'bharti' => 'jobs'];
    $want = array_values(array_unique(array_intersect_key($intent, array_flip($words))));
    $core = array_values(array_filter($words, fn($w) => !isset($intent[$w]) && !in_array($w, ['iti', 'online', 'free', 'pdf', 'for', 'the', 'of', 'and'])));
    if ($core) $words = $core;
    $res = site_search($words, $lim);                                                   // every word, any order
    if ($want) $res = array_merge(array_flip($want), $res);                             // asked-for group first
    if (!$count($res) && count($words) > 1) {                                          // any single word
        foreach ($words as $w) foreach (site_search([$w], $lim) as $k => $rows)
            foreach ($rows as $row) if (!in_array($row['id'], array_column($res[$k], 'id'))) $res[$k][] = $row;
        $broad = (bool)$count($res);
    }
    return [$res, $broad, $want];
}
