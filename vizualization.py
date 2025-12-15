import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
import plotly.express as px

sns.set_theme(style="whitegrid", palette="muted")


def plot_price(price_history):
    plt.figure(figsize=(10, 4))
    plt.plot(price_history, color='tab:blue')
    plt.title("Asset Price Over Time")
    plt.xlabel("Time Step")
    plt.ylabel("Price")
    plt.tight_layout()
    plt.show()


def plot_volatility(vol_history):
    plt.figure(figsize=(10, 4))
    plt.plot(vol_history, color='tab:orange')
    plt.title("Stochastic Volatility Over Time")
    plt.xlabel("Time Step")
    plt.ylabel("Volatility")
    plt.tight_layout()
    plt.show()


def plot_smile(strikes, smile_iv, label=None):
    plt.figure(figsize=(8, 4))
    plt.plot(strikes, smile_iv, marker='o', label=label)
    plt.title("Implied Volatility Smile")
    plt.xlabel("Strike")
    plt.ylabel("Implied Volatility")
    if label:
        plt.legend()
    plt.tight_layout()
    plt.show()


def plot_smile_comparison(strikes, smile_iv, smile_no_iv):
    plt.figure(figsize=(8, 4))
    plt.plot(strikes, smile_iv, marker='o', label="With IV Traders", color='blue')
    plt.plot(strikes, smile_no_iv, marker='o', linestyle='--', label="Without IV Traders", color='red')
    plt.fill_between(strikes, smile_iv, smile_no_iv, color='gray', alpha=0.2)
    plt.title("Volatility Smile Comparison")
    plt.xlabel("Strike")
    plt.ylabel("Implied Volatility")
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_smile_heatmap(smile_matrix, strikes):
    plt.figure(figsize=(10, 6))
    sns.heatmap(smile_matrix, cmap="YlGnBu", xticklabels=strikes)
    plt.title("Smile Evolution Over Time")
    plt.xlabel("Strike")
    plt.ylabel("Time Step")
    plt.tight_layout()
    plt.show()


def plot_smile_surface(smile_matrix, strikes):
    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111, projection='3d')
    X, Y = np.meshgrid(strikes, np.arange(len(smile_matrix)))
    Z = np.array(smile_matrix)
    ax.plot_surface(X, Y, Z, cmap=cm.viridis)
    ax.set_title("Volatility Smile Surface")
    ax.set_xlabel("Strike")
    ax.set_ylabel("Time Step")
    ax.set_zlabel("Implied Volatility")
    plt.tight_layout()
    plt.show()


def plot_price_and_volatility(price_history, vol_history):
    fig, ax1 = plt.subplots(figsize=(10, 4))
    ax1.set_xlabel("Time Step")
    ax1.set_ylabel("Price", color='tab:blue')
    ax1.plot(price_history, color='tab:blue')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    ax2 = ax1.twinx()
    ax2.set_ylabel("Volatility", color='tab:orange')
    ax2.plot(vol_history, color='tab:orange')
    ax2.tick_params(axis='y', labelcolor='tab:orange')
    plt.title("Price and Volatility Over Time")
    plt.tight_layout()
    plt.show()


def plot_kde_comparison(data1, data2, label1="With IV", label2="Without IV"):
    plt.figure(figsize=(8, 4))
    sns.kdeplot(data1, fill=True, label=label1)
    sns.kdeplot(data2, fill=True, label=label2)
    plt.title("Distribution of Implied Volatility")
    plt.xlabel("Implied Volatility")
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_multiple(price, vol, delta):
    fig, axs = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    axs[0].plot(price)
    axs[0].set_title("Asset Price")
    axs[1].plot(vol)
    axs[1].set_title("Volatility")
    axs[2].plot(delta)
    axs[2].set_title("Option Delta")
    plt.xlabel("Time Step")
    plt.tight_layout()
    plt.show()


def plot_interactive_price(price_history):
    fig = px.line(x=range(len(price_history)), y=price_history, title="Asset Price Over Time")
    fig.update_layout(xaxis_title="Time Step", yaxis_title="Price")
    fig.show()
