#!/usr/bin/env python3
"""
Lifetrackr Graph Generator
Generates performance graphs using Python matplotlib
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import argparse
import json
import os
from datetime import datetime, timedelta

# Set style for black and yellow theme
plt.style.use('dark_background')

# Custom colors for the theme
COLORS = {
    'primary_yellow': '#FFD700',
    'bright_yellow': '#FFEB3B', 
    'golden_yellow': '#FFC107',
    'dark_yellow': '#FFA000',
    'accent_yellow': '#FFF59D',
    'black': '#121212',
    'dark_gray': '#1c1c1c',
    'light_gray': '#2a2a2a'
}

def generate_sample_data(period='week'):
    """Generate sample data for demonstration"""
    if period == 'week':
        days = 7
        labels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    elif period == 'month':
        days = 30
        labels = [f'Day {i+1}' for i in range(30)]
    else:
        days = 7
        labels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    
    # Generate sample metrics data
    np.random.seed(42)
    fitness = np.random.randint(5, 10, days) + np.random.randn(days) * 0.5
    productivity = np.random.randint(4, 9, days) + np.random.randn(days) * 0.5
    mood = np.random.randint(5, 10, days) + np.random.randn(days) * 0.5
    sleep = np.random.uniform(5, 9, days)
    
    # Clip values to reasonable ranges
    fitness = np.clip(fitness, 1, 10)
    productivity = np.clip(productivity, 1, 10)
    mood = np.clip(mood, 1, 10)
    sleep = np.clip(sleep, 0, 12)
    
    return {
        'labels': labels,
        'fitness': fitness.tolist(),
        'productivity': productivity.tolist(),
        'mood': mood.tolist(),
        'sleep': sleep.tolist()
    }

def create_performance_graph(data, output_path, period='week'):
    """Create a comprehensive performance graph"""
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.patch.set_facecolor(COLORS['black'])
    
    # Main title
    fig.suptitle('Lifetrackr - Performance Analysis', 
                 fontsize=20, fontweight='bold', 
                 color=COLORS['primary_yellow'],
                 y=0.98)
    
    labels = data['labels']
    
    # Plot 1: Line chart for all metrics
    ax1 = axes[0, 0]
    ax1.set_facecolor(COLORS['dark_gray'])
    
    ax1.plot(labels, data['fitness'], 
             color=COLORS['primary_yellow'], 
             linewidth=2.5, marker='o', markersize=8,
             label='Fitness')
    ax1.plot(labels, data['productivity'], 
             color=COLORS['golden_yellow'], 
             linewidth=2.5, marker='s', markersize=8,
             label='Productivity')
    ax1.plot(labels, data['mood'], 
             color=COLORS['bright_yellow'], 
             linewidth=2.5, marker='^', markersize=8,
             label='Mood')
    
    ax1.set_title('Daily Performance Trends', fontsize=14, 
                  fontweight='bold', color=COLORS['primary_yellow'])
    ax1.set_xlabel('Days', color=COLORS['light_gray'])
    ax1.set_ylabel('Score (1-10)', color=COLORS['light_gray'])
    ax1.legend(loc='upper right', framealpha=0.3)
    ax1.grid(True, alpha=0.2, color=COLORS['light_gray'])
    ax1.set_ylim(0, 11)
    
    # Plot 2: Bar chart for average scores
    ax2 = axes[0, 1]
    ax2.set_facecolor(COLORS['dark_gray'])
    
    categories = ['Fitness', 'Productivity', 'Mood', 'Sleep Quality']
    avg_values = [
        np.mean(data['fitness']),
        np.mean(data['productivity']),
        np.mean(data['mood']),
        np.mean(data['sleep']) * 10 / 9  # Normalize to 10 scale
    ]
    
    bars = ax2.bar(categories, avg_values, 
                   color=[COLORS['primary_yellow'], COLORS['golden_yellow'], 
                          COLORS['bright_yellow'], COLORS['dark_yellow']],
                   edgecolor=COLORS['primary_yellow'], linewidth=2)
    
    # Add value labels on bars
    for bar, val in zip(bars, avg_values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                f'{val:.1f}', ha='center', va='bottom',
                color=COLORS['primary_yellow'], fontweight='bold')
    
    ax2.set_title('Average Performance Scores', fontsize=14,
                  fontweight='bold', color=COLORS['primary_yellow'])
    ax2.set_ylabel('Average Score', color=COLORS['light_gray'])
    ax2.set_ylim(0, 12)
    ax2.grid(True, alpha=0.2, color=COLORS['light_gray'], axis='y')
    
    # Plot 3: Pie chart for time distribution
    ax3 = axes[1, 0]
    ax3.set_facecolor(COLORS['dark_gray'])
    
    # Simulate time distribution
    time_categories = ['Exercise', 'Work/Study', 'Sleep', 'Leisure']
    time_values = [30, 45, 25, 20]  # Percentages
    
    explode = (0.05, 0.05, 0.05, 0.05)
    
    wedges, texts, autotexts = ax3.pie(
        time_values, 
        labels=time_categories,
        autopct='%1.1f%%',
        colors=[COLORS['primary_yellow'], COLORS['golden_yellow'],
                COLORS['dark_yellow'], COLORS['accent_yellow']],
        explode=explode,
        shadow=True,
        startangle=90
    )
    
    for text in texts:
        text.set_color(COLORS['light_gray'])
    for autotext in autotexts:
        autotext.set_color(COLORS['black'])
        autotext.set_fontweight('bold')
    
    ax3.set_title('Time Distribution', fontsize=14,
                  fontweight='bold', color=COLORS['primary_yellow'])
    
    # Plot 4: Sleep hours chart
    ax4 = axes[1, 1]
    ax4.set_facecolor(COLORS['dark_gray'])
    
    sleep_hours = data['sleep']
    bars = ax4.bar(labels, sleep_hours,
                  color=COLORS['dark_yellow'],
                  edgecolor=COLORS['primary_yellow'],
                  linewidth=2)
    
    # Add recommended sleep line
    ax4.axhline(y=8, color=COLORS['primary_yellow'], 
                linestyle='--', linewidth=2, label='Recommended (8h)')
    
    # Add value labels
    for bar, val in zip(bars, sleep_hours):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f'{val:.1f}h', ha='center', va='bottom',
                color=COLORS['primary_yellow'], fontweight='bold')
    
    ax4.set_title('Sleep Hours', fontsize=14,
                  fontweight='bold', color=COLORS['primary_yellow'])
    ax4.set_xlabel('Days', color=COLORS['light_gray'])
    ax4.set_ylabel('Hours', color=COLORS['light_gray'])
    ax4.legend(loc='upper right', framealpha=0.3)
    ax4.grid(True, alpha=0.2, color=COLORS['light_gray'], axis='y')
    ax4.set_ylim(0, 12)
    
    # Adjust layout
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save the figure
    plt.savefig(output_path, 
                facecolor=COLORS['black'],
                edgecolor='none',
                dpi=150,
                bbox_inches='tight',
                pad_inches=0.3)
    
    plt.close()
    
    print(f"Graph saved to: {output_path}")
    return output_path

def create_detailed_trend_graph(data, output_path):
    """Create a detailed trend analysis graph"""
    
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor(COLORS['black'])
    ax.set_facecolor(COLORS['dark_gray'])
    
    labels = data['labels']
    x = np.arange(len(labels))
    width = 0.2
    
    # Create grouped bar chart
    bars1 = ax.bar(x - 1.5*width, data['fitness'], width, 
                   label='Fitness', color=COLORS['primary_yellow'])
    bars2 = ax.bar(x - 0.5*width, data['productivity'], width,
                   label='Productivity', color=COLORS['golden_yellow'])
    bars3 = ax.bar(x + 0.5*width, data['mood'], width,
                   label='Mood', color=COLORS['bright_yellow'])
    bars4 = ax.bar(x + 1.5*width, [s*10/9 for s in data['sleep']], width,
                   label='Sleep (scaled)', color=COLORS['dark_yellow'])
    
    ax.set_xlabel('Days', color=COLORS['light_gray'], fontsize=12)
    ax.set_ylabel('Score', color=COLORS['light_gray'], fontsize=12)
    ax.set_title('Detailed Performance Analysis', fontsize=16,
                 fontweight='bold', color=COLORS['primary_yellow'], pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, color=COLORS['light_gray'])
    ax.legend(loc='upper right', framealpha=0.3)
    ax.grid(True, alpha=0.2, color=COLORS['light_gray'], axis='y')
    ax.set_ylim(0, 12)
    
    # Add value labels on bars
    for bars in [bars1, bars2, bars3, bars4]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom',
                   color=COLORS['primary_yellow'], fontsize=8)
    
    plt.tight_layout()
    
    plt.savefig(output_path,
                facecolor=COLORS['black'],
                edgecolor='none',
                dpi=150,
                bbox_inches='tight',
                pad_inches=0.3)
    
    plt.close()
    
    print(f"Detailed trend graph saved to: {output_path}")
    return output_path

def main():
    """Main function to parse arguments and generate graphs"""
    
    parser = argparse.ArgumentParser(
        description='Lifetrackr Performance Graph Generator'
    )
    parser.add_argument(
        '--period',
        type=str,
        default='week',
        choices=['week', 'month'],
        help='Time period for graph (week or month)'
    )
    parser.add_argument(
        '--output',
        type=str,
        required=True,
        help='Output file path for the graph'
    )
    parser.add_argument(
        '--type',
        type=str,
        default='full',
        choices=['full', 'trend'],
        help='Type of graph to generate'
    )
    
    args = parser.parse_args()
    
    # Generate sample data
    print(f"Generating {args.period} performance graph...")
    data = generate_sample_data(args.period)
    
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Generate the graph
    if args.type == 'trend':
        create_detailed_trend_graph(data, args.output)
    else:
        create_performance_graph(data, args.output, args.period)
    
    print("Graph generation complete!")
    
    # Print data summary
    print("\nData Summary:")
    print(f"  Period: {args.period}")
    print(f"  Avg Fitness: {np.mean(data['fitness']):.2f}")
    print(f"  Avg Productivity: {np.mean(data['productivity']):.2f}")
    print(f"  Avg Mood: {np.mean(data['mood']):.2f}")
    print(f"  Avg Sleep: {np.mean(data['sleep']):.2f} hours")

if __name__ == '__main__':
    main()
