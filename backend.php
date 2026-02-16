<?php
/**
 * Lifetrackr Backend - PHP API for data handling
 * Handles data storage, retrieval, and Python graph generation
 */

// Enable CORS for development
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json");
header("Access-Control-Allow-Methods: GET, POST, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type");

// Handle preflight requests
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Database configuration (using SQLite for simplicity)
$dbFile = __DIR__ . '/lifetrackr.db';

// Initialize database
function initDatabase() {
    global $dbFile;
    
    try {
        $pdo = new PDO("sqlite:$dbFile");
        $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        
        // Create tables if they don't exist
        $pdo->exec("CREATE TABLE IF NOT EXISTS daily_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL UNIQUE,
            fitness INTEGER,
            productivity INTEGER,
            mood INTEGER,
            sleep REAL,
            water INTEGER,
            steps INTEGER,
            exercise INTEGER,
            study REAL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )");
        
        $pdo->exec("CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER DEFAULT 1,
            goal_type TEXT NOT NULL,
            target_value REAL NOT NULL,
            current_value REAL DEFAULT 0,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )");
        
        return $pdo;
    } catch (PDOException $e) {
        http_response_code(500);
        echo json_encode(['error' => 'Database error: ' . $e->getMessage()]);
        exit();
    }
}

// Get JSON input
function getInputData() {
    $input = file_get_contents('php://input');
    return json_decode($input, true);
}

// API Routes
$action = $_GET['action'] ?? '';
$method = $_SERVER['REQUEST_METHOD'];

$pdo = initDatabase();

switch ($action) {
    case 'save_metrics':
        // Save daily metrics
        if ($method === 'POST') {
            $data = getInputData();
            
            if (!isset($data['date'])) {
                http_response_code(400);
                echo json_encode(['error' => 'Date is required']);
                exit();
            }
            
            try {
                $stmt = $pdo->prepare("INSERT OR REPLACE INTO daily_metrics 
                    (date, fitness, productivity, mood, sleep, water, steps, exercise, study) 
                    VALUES (:date, :fitness, :productivity, :mood, :sleep, :water, :steps, :exercise, :study)");
                
                $stmt->execute([
                    ':date' => $data['date'],
                    ':fitness' => $data['fitness'] ?? null,
                    ':productivity' => $data['productivity'] ?? null,
                    ':mood' => $data['mood'] ?? null,
                    ':sleep' => $data['sleep'] ?? null,
                    ':water' => $data['water'] ?? null,
                    ':steps' => $data['steps'] ?? null,
                    ':exercise' => $data['exercise'] ?? null,
                    ':study' => $data['study'] ?? null
                ]);
                
                echo json_encode(['success' => true, 'message' => 'Metrics saved successfully']);
            } catch (PDOException $e) {
                http_response_code(500);
                echo json_encode(['error' => 'Failed to save metrics']);
            }
        }
        break;
        
    case 'get_metrics':
        // Get metrics for a date range
        $startDate = $_GET['start_date'] ?? date('Y-m-d', strtotime('-7 days'));
        $endDate = $_GET['end_date'] ?? date('Y-m-d');
        
        try {
            $stmt = $pdo->prepare("SELECT * FROM daily_metrics 
                WHERE date BETWEEN :start AND :end ORDER BY date ASC");
            $stmt->execute([':start' => $startDate, ':end' => $endDate]);
            $results = $stmt->fetchAll(PDO::FETCH_ASSOC);
            
            echo json_encode(['success' => true, 'data' => $results]);
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to fetch metrics']);
        }
        break;
        
    case 'get_today':
        // Get today's metrics
        $today = date('Y-m-d');
        
        try {
            $stmt = $pdo->prepare("SELECT * FROM daily_metrics WHERE date = :date");
            $stmt->execute([':date' => $today]);
            $result = $stmt->fetch(PDO::FETCH_ASSOC);
            
            echo json_encode(['success' => true, 'data' => $result]);
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to fetch today\'s metrics']);
        }
        break;
        
    case 'generate_graph':
        // Generate graph using Python script
        $period = $_GET['period'] ?? 'week';
        
        try {
            // Call Python script to generate graph
            $pythonScript = __DIR__ . '/graph.py';
            $outputFile = __DIR__ . '/graphs/graph_' . time() . '.png';
            
            // Ensure graphs directory exists
            if (!is_dir(__DIR__ . '/graphs')) {
                mkdir(__DIR__ . '/graphs', 0755, true);
            }
            
            // Execute Python script
            $command = "python \"$pythonScript\" --period $period --output \"$outputFile\" 2>&1";
            $output = shell_exec($command);
            
            if (file_exists($outputFile)) {
                echo json_encode([
                    'success' => true, 
                    'graph_path' => 'graphs/' . basename($outputFile),
                    'python_output' => $output
                ]);
            } else {
                echo json_encode([
                    'success' => false, 
                    'error' => 'Failed to generate graph',
                    'python_output' => $output
                ]);
            }
        } catch (Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Graph generation failed: ' . $e->getMessage()]);
        }
        break;
        
    case 'get_goals':
        // Get all goals
        try {
            $stmt = $pdo->query("SELECT * FROM goals WHERE user_id = 1");
            $results = $stmt->fetchAll(PDO::FETCH_ASSOC);
            
            echo json_encode(['success' => true, 'data' => $results]);
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to fetch goals']);
        }
        break;
        
    case 'update_goal':
        // Update a goal
        if ($method === 'POST') {
            $data = getInputData();
            
            try {
                $stmt = $pdo->prepare("UPDATE goals 
                    SET current_value = :value, updated_at = CURRENT_TIMESTAMP 
                    WHERE goal_type = :type AND user_id = 1");
                
                $stmt->execute([
                    ':value' => $data['value'],
                    ':type' => $data['type']
                ]);
                
                echo json_encode(['success' => true, 'message' => 'Goal updated']);
            } catch (PDOException $e) {
                http_response_code(500);
                echo json_encode(['error' => 'Failed to update goal']);
            }
        }
        break;
        
    default:
        // Default response
        echo json_encode([
            'success' => true, 
            'message' => 'Lifetrackr API is running',
            'version' => '1.0.0',
            'available_actions' => [
                'save_metrics',
                'get_metrics', 
                'get_today',
                'generate_graph',
                'get_goals',
                'update_goal'
            ]
        ]);
        break;
}
?>
