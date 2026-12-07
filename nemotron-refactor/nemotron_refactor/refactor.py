"""Refactorizacion Python basada en AST."""

from __future__ import annotations

import ast


class Refactor:
    def __init__(self, source):
        self.source = source
        self.tree = ast.parse(source)

    def find_usages(self, name):
        usos = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Name) and node.id == name:
                usos.append((node.lineno, node.col_offset))
        return usos

    def extract_variable(self, expr_source, var_name, line):
        lineas = self.source.splitlines()
        idx = line - 1
        if idx < 0 or idx >= len(lineas):
            raise IndexError("linea fuera de rango")
        lineas[idx] = lineas[idx].replace(expr_source, var_name)
        lineas.insert(idx, f"{var_name} = {expr_source}")
        return "\n".join(lineas)

    def rename(self, old, new):
        tree = ast.parse(self.source)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == old:
                node.name = new
            if isinstance(node, ast.ClassDef) and node.name == old:
                node.name = new
            if isinstance(node, ast.arg) and node.arg == old:
                node.arg = new
            if isinstance(node, ast.Name) and node.id == old:
                node.id = new
        return ast.unparse(tree)
