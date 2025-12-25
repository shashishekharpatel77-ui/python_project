from pdb import run
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def run_p1_simulation():
    # 1. Realistic Data Preparation using Pandas
    data_dict = {
        'Student Performance': {'Math': 85, 'Science': 92, 'English': 78, 'CS': 95},
        'Live Sports Score': {'Over 1': 12, 'Over 2': 8, 'Over 3': 15, 'Over 4': 20},
        'Transport Load': {'Route A': 40, 'Route B': 25, 'Route C': 60, 'Route D': 30},
        'Disease Analysis': {'Urban': 500, 'Suburban': 300, 'Rural': 150},
        'Sales Revenue': {'Jan': 5000, 'Feb': 7500, 'Mar': 6000, 'Apr': 9500},
        'Health Index': {'User 1': 22, 'User 2': 28, 'User 3': 24, 'User 4': 21}
    }

    # 2. Modern Dark Styling
    plt.rcParams['text.color'] = 'white'
    plt.rcParams['axes.labelcolor'] = 'white'
    plt.rcParams['xtick.color'] = '#94a3b8'
    plt.rcParams['ytick.color'] = '#94a3b8'
    
    fig, axes = plt.subplots(3, 2, figsize=(15, 10), facecolor='#0f172a')
    fig.suptitle('DATA ANALYZER PRO: LIVE SIMULATION DASHBOARD', fontsize=18, fontweight='bold', color='#38bdf8')
    
    flat_axes = axes.flatten()
    all_bar_containers = []

    for i, (title, content) in enumerate(data_dict.items()):
        ax = flat_axes[i]
        ax.set_facecolor('#1e293b') # Darker card color
        
        # Using Pandas & NumPy for processing
        df = pd.Series(content)
        x = df.index
        y = df.values
        
        # Neon Blue Gradient Bars
        bars = ax.bar(x, y, color='#0ea5e9', edgecolor='#38bdf8', linewidth=1.5, picker=True)
        ax.set_title(title, pad=15, fontweight='bold', color='#38bdf8')
        
        # Removing borders for clean simulation look
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#334155')
        ax.spines['bottom'].set_color('#334155')
        
        # Adding text on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                    f'{height}', ha='center', va='bottom', fontsize=9, color='#7dd3fc')
        
        all_bar_containers.append(bars)

    # 3. INTERACTIVE CLICK LOGIC (Simulation Feel)
    def on_click(event):
        for i, bars in enumerate(all_bar_containers):
            for bar in bars:
                if bar.contains(event)[0]:
                    val = bar.get_height()
                    title = list(data_dict.keys())[i]
                    print(f"🚀 [SIMULATION DATA] {title} -> Selected Value: {val}")
                    # Visual feedback
                    bar.set_color('#7dd3fc')
                    fig.canvas.draw()
                    return

    fig.canvas.mpl_connect('button_press_event', on_click)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
print("System Ready: Click on bars for live simulation data.")

if __name__ == "__main__":
    run_p1_simulation()

    # Save the graph
    plt.savefig('project_output_graph.png', dpi=300, bbox_inches='tight')
    print("Graph saved successfully!")

    # Show the graph
    plt.show()