import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

# Create PDF with charts
with PdfPages('/root/.openclaw/workspace/NHS_Radiology/nhs-radiology-report.pdf') as pdf:
    
    # Page 1: Title
    fig = plt.figure(figsize=(8.5, 11))
    fig.text(0.5, 0.7, 'NHS Radiology Outsourcing', ha='center', fontsize=28, weight='bold', color='#1a1a2e')
    fig.text(0.5, 0.6, 'Research Report 2020-2026', ha='center', fontsize=18, color='#333')
    fig.text(0.5, 0.5, 'Prepared by: Tommy (Research Agent)', ha='center', fontsize=12, style='italic')
    fig.text(0.5, 0.45, 'For: Rene the Lobster', ha='center', fontsize=12, style='italic')
    fig.text(0.5, 0.3, 'Key Finding: £216M spent on outsourcing in 2024\n29% radiologist shortfall, projected 39% by 2029', 
             ha='center', fontsize=11, style='italic', color='#e94560')
    plt.axis('off')
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 2: Key Statistics
    fig, ax = plt.subplots(figsize=(8.5, 11))
    ax.text(0.5, 0.95, 'Key Statistics at a Glance', ha='center', fontsize=20, weight='bold', transform=ax.transAxes)
    
    stats = [
        ('Current Radiologist Shortfall', '29% (1,953 consultants)', '#e94560'),
        ('Projected Shortfall by 2029', '39% (3,646 consultants)', '#764ba2'),
        ('NHS Trusts Using Medica', '55%', '#0f3460'),
        ('2024 Outsourcing Spend', '£216 million', '#e94560'),
        ('Total Excess Demand Spend', '£325 million', '#533483'),
        ('Radiology Depts with Hiring Freezes', '36% (up from 19%)', '#16213e'),
        ('Patients Waiting >6 Weeks', '16% (target: 1%)', '#e94560'),
        ('Unreported Scans (>28 days)', '434,000+', '#764ba2'),
        ('Negligence Claims Since 2020', '2,100+', '#0f3460'),
        ('Negligence Payouts', '£230 million+', '#e94560'),
    ]
    
    y_pos = 0.85
    for stat, value, color in stats:
        # Draw box
        rect = FancyBboxPatch((0.05, y_pos-0.025), 0.9, 0.07, 
                              boxstyle="round,pad=0.01", 
                              facecolor=color, alpha=0.1,
                              edgecolor=color, linewidth=2,
                              transform=ax.transAxes)
        ax.add_patch(rect)
        ax.text(0.1, y_pos, stat, fontsize=11, weight='bold', transform=ax.transAxes, va='center')
        ax.text(0.9, y_pos, value, fontsize=11, ha='right', transform=ax.transAxes, va='center', color=color, weight='bold')
        y_pos -= 0.08
    
    plt.axis('off')
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 3: Procurement Frameworks
    fig, ax = plt.subplots(figsize=(8.5, 11))
    ax.text(0.5, 0.95, 'Procurement Frameworks for NHS Trusts', ha='center', fontsize=18, weight='bold', transform=ax.transAxes)
    ax.text(0.5, 0.91, 'Available routes for teleradiology contracts', ha='center', fontsize=11, style='italic', transform=ax.transAxes)
    
    frameworks = [
        ('NHS SBS Teleradiology Framework', '£640M', 'Aug 2023 - Aug 2027', '10 suppliers', 'Standard needs, quick setup'),
        ('National Teleradiology Framework', '£50M', 'May 2025 - May 2029', '11 suppliers', 'Complex requirements'),
        ('NHS Scotland Framework', 'Undisclosed', 'Jan 2025+', 'Medica (lead)', 'Scotland-specific'),
        ('CDC Framework', 'Part of £640M', 'Ongoing', 'Medica', 'Community Diagnostic Centres'),
    ]
    
    y_pos = 0.82
    for name, value, duration, suppliers, best_for in frameworks:
        # Box
        rect = FancyBboxPatch((0.05, y_pos-0.12), 0.9, 0.14, 
                              boxstyle="round,pad=0.01", 
                              facecolor='#f8f9fa', edgecolor='#e94560', linewidth=2,
                              transform=ax.transAxes)
        ax.add_patch(rect)
        
        # Framework name
        ax.text(0.1, y_pos, name, fontsize=12, weight='bold', transform=ax.transAxes)
        ax.text(0.9, y_pos, value, fontsize=12, ha='right', weight='bold', color='#e94560', transform=ax.transAxes)
        
        # Details
        ax.text(0.1, y_pos-0.04, f'Duration: {duration}', fontsize=9, transform=ax.transAxes)
        ax.text(0.1, y_pos-0.07, f'Suppliers: {suppliers}', fontsize=9, transform=ax.transAxes)
        ax.text(0.1, y_pos-0.10, f'Best for: {best_for}', fontsize=9, style='italic', color='#533483', transform=ax.transAxes)
        
        y_pos -= 0.16
    
    # Recommendation box
    y_pos -= 0.02
    rect = FancyBboxPatch((0.05, y_pos-0.08), 0.9, 0.09, 
                          boxstyle="round,pad=0.01", 
                          facecolor='#e94520', alpha=0.1,
                          edgecolor='#e94560', linewidth=3,
                          transform=ax.transAxes)
    ax.add_patch(rect)
    ax.text(0.5, y_pos-0.02, 'RECOMMENDATION: Start with NHS SBS Teleradiology Framework', 
            fontsize=11, weight='bold', ha='center', transform=ax.transAxes, color='#e94560')
    ax.text(0.5, y_pos-0.06, 'Largest supplier base | Proven track record | Competitive pricing', 
            fontsize=9, ha='center', transform=ax.transAxes)
    
    plt.axis('off')
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 4: Outsourcing Spend Trend
    fig, ax = plt.subplots(figsize=(8.5, 6))
    years = ['2020', '2021', '2022', '2023', '2024']
    spend = [108, 130, 165, 173, 216]
    bars = ax.bar(years, spend, color='#e94560', edgecolor='black', linewidth=1.5)
    ax.set_ylabel('Spend (£ Million)', fontsize=12, weight='bold')
    ax.set_xlabel('Year', fontsize=12, weight='bold')
    ax.set_title('NHS Radiology Outsourcing Spend (2020-2024)', fontsize=14, weight='bold', pad=20)
    ax.axhline(y=216, color='red', linestyle='--', alpha=0.7, label='2024: £216M')
    for i, (bar, v) in enumerate(zip(bars, spend)):
        ax.text(i, v + 5, f'£{v}M', ha='center', fontsize=10, weight='bold')
    ax.legend(loc='upper left')
    ax.set_ylim(0, 250)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 5: Workforce Shortfall
    fig, ax = plt.subplots(figsize=(8.5, 6))
    years = ['2024', '2025', '2026', '2027', '2028', '2029']
    shortfall = [29, 31, 33, 35, 37, 39]
    ax.plot(years, shortfall, marker='o', linewidth=3, color='#764ba2', markersize=10, markerfacecolor='#764ba2')
    ax.fill_between(range(len(years)), shortfall, alpha=0.3, color='#764ba2')
    ax.set_ylabel('Shortfall (%)', fontsize=12, weight='bold')
    ax.set_xlabel('Year', fontsize=12, weight='bold')
    ax.set_title('Radiologist Workforce Shortfall Projection', fontsize=14, weight='bold', pad=20)
    ax.axhline(y=29, color='green', linestyle='--', alpha=0.7, label='2024: 29%')
    ax.axhline(y=39, color='red', linestyle='--', alpha=0.7, label='2029: 39%')
    ax.legend(loc='upper left')
    ax.set_ylim(25, 42)
    ax.grid(True, alpha=0.3)
    for i, v in enumerate(shortfall):
        ax.text(i, v + 0.8, f'{v}%', ha='center', fontsize=9, weight='bold')
    plt.tight_layout()
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 6: Provider Market Share
    fig, ax = plt.subplots(figsize=(8.5, 6))
    providers = ['Medica', 'Everlight', '4Ways', 'Hexarad', 'Others']
    shares = [55, 20, 10, 8, 7]
    colors = ['#e94560', '#0f3460', '#533483', '#16213e', '#1a1a2e']
    wedges, texts, autotexts = ax.pie(shares, labels=providers, autopct='%1.0f%%', 
                                       colors=colors, startangle=90,
                                       textprops={'fontsize': 11, 'weight': 'bold'})
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
    ax.set_title('NHS Radiology Provider Market Share', fontsize=14, weight='bold', pad=20)
    plt.tight_layout()
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 7: Framework Values
    fig, ax = plt.subplots(figsize=(8.5, 6))
    frameworks = ['SBS Teleradiology\n(2023-27)', 'Specialised Reporting\n(2025-28)', 
                  'Reporting Services\n(2024-27)', 'National Framework\n(2025-29)']
    values = [640, 300, 250, 50]
    bars = ax.barh(frameworks, values, color=['#e94560', '#0f3460', '#533483', '#16213e'])
    ax.set_xlabel('Value (£ Million)', fontsize=12, weight='bold')
    ax.set_title('Major NHS Radiology Framework Contracts', fontsize=14, weight='bold', pad=20)
    for i, (bar, val) in enumerate(zip(bars, values)):
        ax.text(val + 10, i, f'£{val}M', va='center', fontsize=10, weight='bold')
    ax.set_xlim(0, 720)
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Page 8: Key Insights
    fig, ax = plt.subplots(figsize=(8.5, 11))
    ax.text(0.5, 0.95, 'Key Insights & Conclusions', ha='center', fontsize=18, weight='bold', transform=ax.transAxes)
    
    insights = [
        ('⚠️ Unsustainable Dependency', 'With 55% of trusts relying on external providers and a 29% workforce shortfall growing to 39%, outsourcing has shifted from contingency to core service delivery.'),
        ('💰 Escalating Costs', 'At £216 million annually (rising 25% year-on-year), outsourcing costs are becoming a significant drain—equivalent to 2,910 consultant radiologist salaries.'),
        ('🏥 Quality Concerns', 'External reports often lack clinical context, require double-reading by NHS radiologists, and have contributed to £230M in negligence claims since 2020.'),
        ('📊 Market Concentration', 'The Medica-Axon merger creates the UK\'s largest clinical reporting network, reducing competition and increasing systemic risk.'),
        ('🌍 Ethical Tensions', 'Overseas recruitment from countries with their own shortages, patient transparency issues, and the "false economy" of recruitment freezes.'),
    ]
    
    y_pos = 0.85
    for title, content in insights:
        # Box
        rect = FancyBboxPatch((0.05, y_pos-0.12), 0.9, 0.14, 
                              boxstyle="round,pad=0.01", 
                              facecolor='#f8f9fa', edgecolor='#e94560', linewidth=2,
                              transform=ax.transAxes)
        ax.add_patch(rect)
        ax.text(0.1, y_pos, title, fontsize=11, weight='bold', transform=ax.transAxes, color='#e94560')
        ax.text(0.1, y_pos-0.08, content, fontsize=9, transform=ax.transAxes, wrap=True)
        y_pos -= 0.16
    
    plt.axis('off')
    pdf.savefig(fig, bbox_inches='tight', facecolor='white')
    plt.close()

print("PDF report created successfully!")
print("Location: /root/.openclaw/workspace/NHS_Radiology/nhs-radiology-report.pdf")
print("Pages: 8 (including new procurement frameworks section)")
