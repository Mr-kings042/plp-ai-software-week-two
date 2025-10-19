"""Small runner for the AI for Sustainable Development demo.

Usage: python main.py --notebook
"""

import argparse
import os
import webbrowser


def open_notebook(path: str):
	"""Open the notebook file in the default browser (Jupyter must be running)."""
	if not os.path.exists(path):
		print(f"Notebook not found: {path}")
		return
	webbrowser.open_new_tab(path)


def main():
	p = argparse.ArgumentParser(description="AI for SDG demo runner")
	p.add_argument("--notebook", action="store_true", help="Open the project notebook (file path will open in browser)")
	args = p.parse_args()

	nb_path = os.path.join(os.path.dirname(__file__), "ai_sdg_project.ipynb")

	if args.notebook:
		print("Opening notebook file (Jupyter server may be required).")
		open_notebook(nb_path)
	else:
		print("AI for Sustainable Development - SDG 7: Solar Potential demo")
		print("Run with --notebook to open the notebook file in your browser.")


if __name__ == '__main__':
	main()

