"""Executa a análise canônica do notebook e exporta sua versão de leitura."""
import argparse
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', type=Path, default=Path(__file__).parent / 'data')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    os.environ['STORE_SALES_DATA'] = str(args.data_dir.resolve())
    notebook_path = root / 'notebooks' / 'analise.ipynb'
    notebook = nbformat.read(notebook_path, as_version=4)
    kernel_specs = KernelSpecManager(kernel_dirs=[str(Path(sys.prefix) / 'share/jupyter/kernels')])
    manager = KernelManager(kernel_name='python3', kernel_spec_manager=kernel_specs)
    manager.kernel_spec.argv[0] = sys.executable
    client = NotebookClient(notebook, km=manager, timeout=600, resources={'metadata': {'path': str(root)}})
    client.execute()
    nbformat.write(notebook, notebook_path)
    exporter = HTMLExporter(template_name='lab')
    exporter.exclude_input = True
    html, _ = exporter.from_notebook_node(notebook)
    (root / 'resultados' / 'relatorio.html').write_text(html, encoding='utf-8')
    print('Notebook executado e relatório salvo em resultados/relatorio.html.')


if __name__ == '__main__':
    main()
