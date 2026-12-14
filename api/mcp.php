<?php
/* COPA MCQ – public, read-only MCP server (Model Context Protocol, Streamable HTTP transport, stateless).
   Endpoint: https://copamcq.com/api/mcp.php   (server card: /.well-known/mcp/server-card.json)
   Tools: search_copa_questions, list_copa_modules, get_copa_quiz, list_copa_pages.
   Uses only the static question bank (data/questions.js) – no database, no login, no secrets. */
declare(strict_types=1);

const MCP_NAME = 'copamcq';
const MCP_VERSION = '1.0.0';
const MCP_PROTOCOLS = ['2025-06-18', '2025-03-26', '2024-11-05'];
const SITE = 'https://copamcq.com';

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version');
header('X-Robots-Tag: noindex');
$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'OPTIONS') { http_response_code(204); exit; }
if ($method === 'GET') {   // no server-initiated stream; describe the endpoint for humans
    http_response_code(405);
    header('Allow: POST, OPTIONS');
    header('Content-Type: application/json');
    echo json_encode(['name' => MCP_NAME, 'version' => MCP_VERSION, 'transport' => 'streamable-http (POST JSON-RPC 2.0)',
        'server_card' => SITE . '/.well-known/mcp/server-card.json']);
    exit;
}
if ($method !== 'POST') { http_response_code(405); exit; }

$MODULES = [1 => 'Introduction to Computer System', 'Windows OS', 'Booting Process', 'DOS Interface & Linux OS', 'Word Processing Software',
    'Spreadsheet Application', 'PowerPoint Presentation', 'Database Concepts (SQL & DBMS)', 'Network Communication & Concepts',
    'Web Design Concepts (HTML & CSS)', 'JavaScript Introduction & Web Hosting', 'Advance Excel & Power BI', 'E-Commerce',
    'Cloud Computing & Software Development', 'Introduction to Python'];
$PAGES = [
    ['modules', '/modules.html', 'All 15 COPA modules – module-wise MCQ practice'], ['exam', '/exam.html', 'CBT mock test'],
    ['question_bank', '/question-bank.html', 'Question bank with answers'], ['study', '/study.html', 'Study material hub'],
    ['syllabus', '/trade-syllabus.html', 'ITI COPA trade syllabus'], ['es', '/es.html', 'Employability Skills'],
    ['live_practice', '/live-practice.html', 'Live HTML/CSS/JS/Python editor'], ['programs', '/programs.html', '200 practical programs'],
    ['web_design', '/web-design.html', '70 HTML web design practicals'], ['excel_lab', '/excel-lab.html', 'Excel formula lab'],
    ['typing_lab', '/typing-lab.html', 'Typing lab'], ['about', '/about.html', 'About & contact'],
    ['terms', '/terms.html', 'Terms & Conditions'], ['privacy', '/privacy.html', 'Privacy Policy'], ['llms', '/llms.txt', 'Site summary for AI'],
];

function questions(): array {
    static $q = null;
    if ($q !== null) return $q;
    $s = @file_get_contents(__DIR__ . '/../data/questions.js');
    $a = $s === false ? false : strpos($s, '[');
    $b = $s === false ? false : strrpos($s, ']');
    $q = ($a !== false && $b !== false) ? (json_decode(substr($s, $a, $b - $a + 1), true) ?: []) : [];
    return $q;
}
function lang_of($l): string { return in_array($l, ['hi', 'mr'], true) ? $l : 'en'; }
function fmt_q(array $q, string $l): array {
    $t = $q[$l] ?? $q['en'];
    $o = ['id' => $q['id'], 'module' => $q['m'], 'question' => $t['q'], 'options' => $t['o'], 'answer' => 'ABCD'[$q['a']] . ') ' . $t['o'][$q['a']]];
    if (!empty($q['code'])) $o['code'] = $q['code'];
    if (!empty($q['x'][$l])) $o['explanation'] = $q['x'][$l];
    return $o;
}
function int_arg(array $a, string $k, int $def, int $min, int $max): int {
    $v = isset($a[$k]) && is_numeric($a[$k]) ? (int) $a[$k] : $def;
    return max($min, min($max, $v));
}
function mod_url(int $m): string { return SITE . sprintf('/modules/module-%02d.html', $m); }

$TOOLS = [
    ['name' => 'search_copa_questions', 'title' => 'Search COPA questions',
     'description' => 'Search the ITI COPA question bank (MCQs with answers and explanations) by keyword. Optional module filter (1-15) and language (en, hi, mr).',
     'inputSchema' => ['type' => 'object', 'properties' => [
         'query' => ['type' => 'string', 'description' => 'Keyword(s) to find in questions, options and explanations'],
         'module' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 15, 'description' => 'COPA module number (optional)'],
         'lang' => ['type' => 'string', 'enum' => ['en', 'hi', 'mr'], 'description' => 'Language (default en)'],
         'limit' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 50, 'description' => 'Maximum results (default 10)']], 'required' => ['query']],
     'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false]],
    ['name' => 'list_copa_modules', 'title' => 'List COPA modules',
     'description' => 'List the 15 ITI COPA trade modules with the number of MCQs and the practice page URL.',
     'inputSchema' => ['type' => 'object', 'properties' => new stdClass()], 'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false]],
    ['name' => 'get_copa_quiz', 'title' => 'Random COPA quiz',
     'description' => 'Get random ITI COPA practice MCQs (with answers) for a quick quiz, optionally from one module.',
     'inputSchema' => ['type' => 'object', 'properties' => [
         'module' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 15],
         'count' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 20, 'description' => 'Number of questions (default 5)'],
         'lang' => ['type' => 'string', 'enum' => ['en', 'hi', 'mr']]]],
     'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false]],
    ['name' => 'list_copa_pages', 'title' => 'List website pages',
     'description' => 'List the main pages of copamcq.com (practice, mock test, study material, labs, about, contact, legal) with URLs.',
     'inputSchema' => ['type' => 'object', 'properties' => new stdClass()], 'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false]],
];

function call_tool(string $name, array $a): array {
    global $MODULES, $PAGES;
    $Q = questions();
    switch ($name) {
        case 'search_copa_questions':
            $s = mb_strtolower(trim((string) ($a['query'] ?? '')));
            $l = lang_of($a['lang'] ?? 'en');
            $m = int_arg($a, 'module', 0, 0, 15);
            $lim = int_arg($a, 'limit', 10, 1, 50);
            $words = $s === '' ? [] : preg_split('/\s+/u', $s);
            $r = array_values(array_filter($Q, function ($q) use ($words, $m, $l) {
                if ($m && $q['m'] !== $m) return false;
                $t = $q[$l] ?? $q['en'];
                $hay = mb_strtolower(implode(' ', array_merge([$q['en']['q'], $t['q'], $q['code'] ?? '', $q['x']['en'] ?? ''], $q['en']['o'], $t['o'])));
                foreach ($words as $w) if (mb_strpos($hay, $w) === false) return false;
                return true;
            }));
            return ['total' => count($r), 'results' => array_map(fn($q) => fmt_q($q, $l), array_slice($r, 0, $lim)),
                    'more' => SITE . '/question-bank.html?q=' . rawurlencode((string) ($a['query'] ?? ''))];
        case 'list_copa_modules':
            $out = [];
            foreach ($MODULES as $id => $n) $out[] = ['id' => $id, 'name' => $n, 'mcqs' => count(array_filter($Q, fn($q) => $q['m'] === $id)), 'url' => mod_url($id)];
            return $out;
        case 'get_copa_quiz':
            $m = int_arg($a, 'module', 0, 0, 15);
            $n = int_arg($a, 'count', 5, 1, 20);
            $l = lang_of($a['lang'] ?? 'en');
            $pool = array_values(array_filter($Q, fn($q) => !$m || $q['m'] === $m));
            shuffle($pool);
            return array_map(fn($q) => fmt_q($q, $l), array_slice($pool, 0, $n));
        case 'list_copa_pages':
            return array_map(fn($p) => ['page' => $p[0], 'url' => SITE . $p[1], 'about' => $p[2]], $PAGES);
    }
    throw new InvalidArgumentException('Unknown tool: ' . $name);
}

function handle($msg) {
    global $TOOLS;
    if (!is_array($msg) || ($msg['jsonrpc'] ?? '') !== '2.0' || !isset($msg['method'])) {
        return ['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32600, 'message' => 'Invalid Request']];
    }
    $isNote = !array_key_exists('id', $msg);
    $id = $msg['id'] ?? null;
    $p = is_array($msg['params'] ?? null) ? $msg['params'] : [];
    $ok = fn($r) => ['jsonrpc' => '2.0', 'id' => $id, 'result' => $r];
    $err = fn($c, $m) => ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $c, 'message' => $m]];
    switch ($msg['method']) {
        case 'initialize':
            $want = (string) ($p['protocolVersion'] ?? '');
            $res = $ok(['protocolVersion' => in_array($want, MCP_PROTOCOLS, true) ? $want : MCP_PROTOCOLS[0],
                'capabilities' => ['tools' => ['listChanged' => false]],
                'serverInfo' => ['name' => MCP_NAME, 'title' => 'COPA MCQ', 'version' => MCP_VERSION, 'websiteUrl' => SITE],
                'instructions' => 'Read-only access to the free ITI COPA question bank of copamcq.com (355 MCQs, 15 modules, English/Hindi/Marathi).']);
            break;
        case 'ping': $res = $ok(new stdClass()); break;
        case 'tools/list': $res = $ok(['tools' => $TOOLS]); break;
        case 'tools/call':
            try {
                $data = call_tool((string) ($p['name'] ?? ''), is_array($p['arguments'] ?? null) ? $p['arguments'] : []);
                $res = $ok(['content' => [['type' => 'text', 'text' => json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT)]],
                            'isError' => false]);
            } catch (InvalidArgumentException $e) { $res = $err(-32602, $e->getMessage()); }
            break;
        case 'resources/list': $res = $ok(['resources' => []]); break;
        case 'prompts/list': $res = $ok(['prompts' => []]); break;
        default: $res = $isNote ? null : $err(-32601, 'Method not found');
    }
    return $isNote ? null : $res;
}

$body = json_decode((string) file_get_contents('php://input'), true);
if ($body === null) {
    header('Content-Type: application/json');
    echo json_encode(['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32700, 'message' => 'Parse error']]);
    exit;
}
$batch = is_array($body) && array_is_list($body);
$out = array_values(array_filter(array_map('handle', $batch ? $body : [$body]), fn($r) => $r !== null));
if (!$out) { http_response_code(202); exit; }   // notifications only
header('Content-Type: application/json; charset=utf-8');
echo json_encode($batch ? $out : $out[0], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
