import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]

# 创建有向图
G = nx.DiGraph()

# 添加节点
nodes = {
    "ADF": "汽车需求预测",
    "ASO": "车企半导体订单",
    "SSB": "半导体供应商积压订单",
    "DLT": "交付周期",
    "APD": "车企生产延迟",
    "CIL": "芯片库存水平",
    "SPC": "半导体产能",
    "InfoDelay": "信息延迟",
    "ProdDelay": "生产延迟",
    "CapDelay": "产能延迟"
}

G.add_nodes_from(nodes.keys())

# 添加边（因果关系）
edges = [
    # R1 需求放大回路
    ("ADF", "ASO", {"label": "+", "loop": "R1"}),
    ("ASO", "SSB", {"label": "+", "loop": "R1"}),
    ("SSB", "DLT", {"label": "+", "loop": "R1"}),
    ("DLT", "ADF", {"label": "+", "loop": "R1"}),

    # R2 生产恐慌回路
    ("APD", "ASO", {"label": "+", "loop": "R2"}),
    ("ASO", "SSB", {"label": "+", "loop": "R2"}),
    ("SSB", "APD", {"label": "+", "loop": "R2"}),

    # B1 库存修正回路
    ("CIL", "ASO", {"label": "-", "loop": "B1"}),
    ("ASO", "SSB", {"label": "-", "loop": "B1"}),
    ("SSB", "CIL", {"label": "-", "loop": "B1"}),

    # B2 产能调整回路
    ("SSB", "SPC", {"label": "+", "loop": "B2"}),
    ("SPC", "SSB", {"label": "-", "loop": "B2"}),

    # 延迟关联
    ("InfoDelay", "ADF", {"label": "影响", "loop": "延迟"}),
    ("ProdDelay", "SSB", {"label": "影响", "loop": "延迟"}),
    ("CapDelay", "SPC", {"label": "影响", "loop": "延迟"})
]

G.add_edges_from([(u, v, d) for u, v, d in edges])

# 定义节点位置（手动布局以获得更好的可视化效果）
pos = {
    "ADF": (0, 2),
    "ASO": (2, 2),
    "SSB": (3, 1),
    "DLT": (1, 0),
    "APD": (0, 1),
    "CIL": (2, 0),
    "SPC": (4, 0),
    "InfoDelay": (-1, 1.5),
    "ProdDelay": (4, 1.5),
    "CapDelay": (5, 0)
}

# 创建画布
plt.figure(figsize=(14, 10))

# 绘制节点
node_colors = []
for node in G.nodes():
    if node in ["InfoDelay", "ProdDelay", "CapDelay"]:
        node_colors.append("#555555")  # 延迟节点颜色
    else:
        node_colors.append("#444444")  # 普通节点颜色

nx.draw_networkx_nodes(G, pos, node_size=3000, node_color=node_colors,
                       edgecolors='w', linewidths=2)

# 绘制节点标签
nx.draw_networkx_labels(G, pos, labels={k: v for k, v in nodes.items()},
                        font_size=12, font_family="SimHei", font_color='white')

# 绘制边（按回路分类）
loops = {"R1": "#e74c3c", "R2": "#e67e22", "B1": "#27ae60", "B2": "#3498db", "延迟": "#95a5a6"}

for loop, color in loops.items():
    loop_edges = [(u, v) for u, v, d in G.edges(data=True) if d["loop"] == loop]
    edge_labels = {(u, v): d["label"] for u, v, d in G.edges(data=True) if d["loop"] == loop}

    # 绘制边
    nx.draw_networkx_edges(
        G, pos, edgelist=loop_edges, width=2.5, alpha=0.8,
        edge_color=color, arrowsize=20, arrowstyle='->'
    )

    # 绘制边标签
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=edge_labels, font_size=10,
        font_family="SimHei", font_color='white'
    )

# 添加图例
legend_items = [
    Line2D([0], [0], color=loops["R1"], lw=4, label='R1: 需求放大回路'),
    Line2D([0], [0], color=loops["R2"], lw=4, label='R2: 生产恐慌回路'),
    Line2D([0], [0], color=loops["B1"], lw=4, label='B1: 库存修正回路'),
    Line2D([0], [0], color=loops["R2"], lw=4, label='R2: 产能调整回路'),
    Line2D([0], [0], color=loops["延迟"], lw=4, label='延迟因素')
]

plt.legend(handles=legend_items, loc='upper right', fontsize=12)

# 添加标题和说明
plt.title("供应链因果循环图 (CLD)", fontsize=16, fontweight='bold')
plt.figtext(0.5, 0.01, "说明: + 表示正反馈(同向变化), - 表示负反馈(反向变化)",
            ha="center", fontsize=12)

# 设置背景和样式
plt.axis('off')
plt.tight_layout()
plt.gca().set_facecolor('#1E1E1E')

# 保存图像或显示
plt.savefig("supply_chain_cld.png", dpi=300, bbox_inches='tight')
plt.show()