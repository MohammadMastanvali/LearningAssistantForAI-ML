import os
import matplotlib.pyplot as plt
from datetime import datetime
import numpy as np
import textwrap


def generate_image(topic: str):
    """
    Automatically generates an image visualization for any topic.
    Uses matplotlib (stable, offline, no API keys).
    """

    # Ensure output folder exists
    os.makedirs("generated_images", exist_ok=True)

    # Generate unique filename
    filename = f"image_{datetime.now().strftime('%Y%m%d%H%M%S')}.png"
    filepath = os.path.join("generated_images", filename)

    # Create sample data (conceptual visualization)
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    # Create figure
    plt.figure(figsize=(8, 4))
    plt.plot(x, y, linewidth=2)

    # Title and labels
    plt.title(f"Visualization: {topic}", fontsize=14)
    plt.xlabel("Input")
    plt.ylabel("Output")
    plt.grid(True)

    # Add topic text inside image
    wrapped_text = "\n".join(textwrap.wrap(topic, width=35))
    plt.text(
        0.5, 0.15,
        wrapped_text,
        transform=plt.gca().transAxes,
        fontsize=10,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round", facecolor="#4CAF50", alpha=0.3)
    )

    # Save image
    plt.tight_layout()
    plt.savefig(filepath, dpi=150)
    plt.close()

    return filename
