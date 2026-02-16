// Lifetrackr - JavaScript for interactivity and charts

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the app
    initDateDisplay();
    initSliders();
    initCharts();
    initTrackingForm();
    initGoals();
    loadData();
});

// Display current date
function initDateDisplay() {
    const dateElement = document.getElementById('currentDate');
    const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    dateElement.textContent = new Date().toLocaleDateString('en-US', options);
}

// Initialize slider values
function initSliders() {
    const sliders = ['fitness', 'productivity', 'mood'];
    
    sliders.forEach(sliderId => {
        const slider = document.getElementById(sliderId);
        const valueDisplay = document.getElementById(sliderId + 'Value');
        
        slider.addEventListener('input', function() {
            valueDisplay.textContent = this.value;
        });
    });
}

// Initialize Charts
function initCharts() {
    // Weekly Performance Chart
    const weeklyCtx = document.getElementById('weeklyChart').getContext('2d');
    window.weeklyChart = new Chart(weeklyCtx, {
        type: 'line',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            datasets: [
                {
                    label: 'Fitness',
                    data: [7, 8, 6, 9, 7, 8, 0],
                    borderColor: '#FFD700',
                    backgroundColor: 'rgba(255, 215, 0, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Productivity',
                    data: [6, 7, 8, 5, 9, 6, 0],
                    borderColor: '#FFC107',
                    backgroundColor: 'rgba(255, 193, 7, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Mood',
                    data: [8, 6, 7, 8, 7, 9, 0],
                    borderColor: '#FFEB3B',
                    backgroundColor: 'rgba(255, 235, 59, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#ffffff' }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 10,
                    grid: { color: 'rgba(255, 255, 255, 0.1)' },
                    ticks: { color: '#b0b0b0' }
                },
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.1)' },
                    ticks: { color: '#b0b0b0' }
                }
            }
        }
    });

    // Category Breakdown Chart
    const categoryCtx = document.getElementById('categoryChart').getContext('2d');
    window.categoryChart = new Chart(categoryCtx, {
        type: 'doughnut',
        data: {
            labels: ['Fitness', 'Productivity', 'Mood', 'Sleep', 'Water', 'Exercise'],
            datasets: [{
                data: [25, 20, 15, 20, 10, 10],
                backgroundColor: [
                    '#FFD700',
                    '#FFC107',
                    '#FFEB3B',
                    '#FFA000',
                    '#FFF59D',
                    '#FFEE58'
                ],
                borderColor: '#1c1c1c',
                borderWidth: 3
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { color: '#ffffff' }
                }
            }
        }
    });

    // Performance Trends Chart
    const trendCtx = document.getElementById('trendChart').getContext('2d');
    window.trendChart = new Chart(trendCtx, {
        type: 'bar',
        data: {
            labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
            datasets: [
                {
                    label: 'Fitness',
                    data: [65, 72, 78, 85],
                    backgroundColor: '#FFD700'
                },
                {
                    label: 'Productivity',
                    data: [60, 68, 75, 82],
                    backgroundColor: '#FFC107'
                },
                {
                    label: 'Mood',
                    data: [70, 65, 80, 75],
                    backgroundColor: '#FFEB3B'
                },
                {
                    label: 'Sleep',
                    data: [55, 60, 70, 72],
                    backgroundColor: '#FFA000'
                }
            ]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#ffffff' }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    grid: { color: 'rgba(255, 255, 255, 0.1)' },
                    ticks: { color: '#b0b0b0' }
                },
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.1)' },
                    ticks: { color: '#b0b0b0' }
                }
            }
        }
    });
}

// Initialize Tracking Form
function initTrackingForm() {
    const form = document.getElementById('trackingForm');
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Get form values
        const data = {
            fitness: document.getElementById('fitness').value,
            productivity: document.getElementById('productivity').value,
            mood: document.getElementById('mood').value,
            sleep: document.getElementById('sleep').value,
            water: document.getElementById('water').value,
            steps: document.getElementById('steps').value,
            exercise: document.getElementById('exercise').value,
            study: document.getElementById('study').value,
            date: new Date().toISOString().split('T')[0]
        };
        
        // Save to localStorage (in production, this would go to PHP backend)
        saveData(data);
        
        // Update UI
        updateDashboard(data);
        
        // Show success message
        alert('Progress saved successfully! 🎉');
    });
}

// Save data (localStorage for demo, PHP in production)
function saveData(data) {
    let history = JSON.parse(localStorage.getItem('lifetrackr_history') || '[]');
    history.push(data);
    localStorage.setItem('lifetrackr_history', JSON.stringify(history));
    
    // Also save current day
    localStorage.setItem('lifetrackr_today', JSON.stringify(data));
}

// Load data on page load
function loadData() {
    const today = localStorage.getItem('lifetrackr_today');
    if (today) {
        updateDashboard(JSON.parse(today));
    }
}

// Update Dashboard with data
function updateDashboard(data) {
    // Update stat cards
    document.getElementById('fitnessScore').textContent = data.fitness + '/10';
    document.getElementById('productivityScore').textContent = data.productivity + '/10';
    document.getElementById('moodScore').textContent = data.mood + '/10';
    document.getElementById('sleepScore').textContent = data.sleep + ' hrs';
    
    // Update progress bars
    document.getElementById('fitnessProgress').style.width = (data.fitness * 10) + '%';
    document.getElementById('productivityProgress').style.width = (data.productivity * 10) + '%';
    document.getElementById('moodProgress').style.width = (data.mood * 10) + '%';
    document.getElementById('sleepProgress').style.width = ((data.sleep / 8) * 100) + '%';
    
    // Update goals
    updateGoals(data);
}

// Initialize Goals
function initGoals() {
    // Set up goal progress circles
    const goals = [
        { id: 'stepsGoal', current: 0, target: 10000 },
        { id: 'sleepGoal', current: 0, target: 8 },
        { id: 'waterGoal', current: 0, target: 10 },
        { id: 'exerciseGoal', current: 0, target: 60 }
    ];
    
    goals.forEach(goal => {
        updateGoalCircle(goal.id, 0);
    });
}

// Update Goal Circles
function updateGoals(data) {
    updateGoalCircle('stepsGoal', parseInt(data.steps), 10000);
    updateGoalCircle('sleepGoal', parseFloat(data.sleep), 8);
    updateGoalCircle('waterGoal', parseInt(data.water), 10);
    updateGoalCircle('exerciseGoal', parseInt(data.exercise), 60);
}

function updateGoalCircle(elementId, current, target = null) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    let percentage = 0;
    if (target) {
        percentage = Math.min((current / target) * 100, 100);
    } else {
        percentage = current; // Use current as percentage if no target
    }
    
    element.style.background = `conic-gradient(#FFD700 ${percentage * 3.6}deg, #2a2a2a 0deg)`;
    element.querySelector('.progress-text').textContent = Math.round(percentage) + '%';
}

// Generate Python Graph
document.getElementById('generateGraph')?.addEventListener('click', function() {
    const button = this;
    const outputDiv = document.getElementById('graphOutput');
    const img = document.getElementById('pythonGraph');
    
    button.textContent = 'Generating...';
    button.disabled = true;
    
    // In production, this would call the Python script via PHP
    // For demo, we'll show a message
    setTimeout(() => {
        // Simulate Python graph generation
        outputDiv.innerHTML = '<p style="color: #FFD700;">Python graph generation requires server setup.<br>In production, this would call graph.py via PHP backend.</p>';
        
        button.textContent = 'Generate Graph with Python';
        button.disabled = false;
    }, 1500);
});

// Smooth scroll for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Update active nav link on scroll
window.addEventListener('scroll', function() {
    const sections = document.querySelectorAll('section');
    const navLinks = document.querySelectorAll('.nav-links a');
    
    let current = '';
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        
        if (scrollY >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });
    
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + current) {
            link.classList.add('active');
        }
    });
});

// PHP Backend integration (for production)
async function sendToBackend(data) {
    try {
        const response = await fetch('backend.php', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            const result = await response.json();
            console.log('Data saved to backend:', result);
            return result;
        }
    } catch (error) {
        console.error('Error sending to backend:', error);
    }
    return null;
}

// Call Python script for graph generation (for production)
async function generatePythonGraph(period = 'week') {
    try {
        const response = await fetch(`backend.php?action=generate_graph&period=${period}`);
        
        if (response.ok) {
            const data = await response.json();
            if (data.graph_path) {
                document.getElementById('pythonGraph').src = data.graph_path;
                document.getElementById('pythonGraph').style.display = 'block';
            }
        }
    } catch (error) {
        console.error('Error generating Python graph:', error);
    }
}
