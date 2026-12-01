import sys
import os
import re
from antlr4 import *
from PythonSubsetLexer import PythonSubsetLexer
from PythonSubsetParser import PythonSubsetParser
from PythonSubsetVisitor import PythonSubsetVisitor  # IMPORTANTE: Herencia correcta
from graphviz import Digraph


def print_tree(node, parser, indent=0):
    """Imprime el árbol sintáctico estructurado en consola."""
    rule_name = parser.ruleNames[node.getRuleIndex()] if hasattr(node, 'getRuleIndex') else str(node)
    print("  " * indent + f"└─ {rule_name}")

    if hasattr(node, 'children') and node.children:
        for child in node.children:
            print_tree(child, parser, indent + 1)


def generate_tree_png(node, parser, output_filename="arbol_sintactico"):
    """Genera un archivo PNG del árbol sintáctico con Graphviz."""
    dot = Digraph(comment="Árbol Sintáctico", format="png")
    dot.attr('node', shape='ellipse', fontname='Helvetica')

    node_counter = 0

    def add_nodes(curr_node):
        nonlocal node_counter
        current_id = str(node_counter)
        node_counter += 1

        if hasattr(curr_node, 'getRuleIndex'):
            label = parser.ruleNames[curr_node.getRuleIndex()]
        else:
            label = str(curr_node)

        dot.node(current_id, label)

        if hasattr(curr_node, 'children') and curr_node.children:
            for child in curr_node.children:
                child_id = add_nodes(child)
                dot.edge(current_id, child_id)

        return current_id

    add_nodes(node)

    try:
        output_path = dot.render(filename=output_filename, cleanup=True)
        print(f"\n🖼️  Imagen del árbol guardada exitosamente en: {output_filename}.png")
    except Exception as e:
        print(f"\n⚠️ No se pudo generar la imagen PNG. Verifica que Graphviz esté instalado en el sistema: {e}")


class JavaTranspilerVisitor(PythonSubsetVisitor):
    """Genera código Java recorriendo el árbol de ANTLR con bloques e inferencia de tipos."""

    def __init__(self, class_name="Main"):
        self.java_code = []
        self.indent_level = 2
        sanitized = re.sub(r"\W|^(?=\d)", "_", class_name)
        self.class_name = sanitized if sanitized else "Main"
        self.declared_vars = set()
        self.bool_vars = set()
        self.var_types = {}

    def get_indent(self):
        return "    " * self.indent_level

    def _split_joined_logical_vars(self, seg):
        """Separa identificadores pegados con 'and' u 'or' cuando coinciden con variables conocidas."""
        known_vars = sorted(self.declared_vars, key=len, reverse=True)
        if len(known_vars) < 2:
            return seg

        for v1 in known_vars:
            for v2 in known_vars:
                if v1 == v2:
                    continue
                pattern_and = re.compile(
                    rf"(?<![A-Za-z0-9_]){re.escape(v1)}and{re.escape(v2)}(?![A-Za-z0-9_])"
                )
                seg = pattern_and.sub(f"{v1} && {v2}", seg)

                pattern_or = re.compile(
                    rf"(?<![A-Za-z0-9_]){re.escape(v1)}or{re.escape(v2)}(?![A-Za-z0-9_])"
                )
                seg = pattern_or.sub(f"{v1} || {v2}", seg)

        return seg

    def _translate_expr(self, expr_text):
        """Traduce operadores y literales de Python a Java respetando cadenas literales."""
        parts = re.split(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')', expr_text)
        for i in range(0, len(parts), 2):
            seg = parts[i]
            seg = self._split_joined_logical_vars(seg)
            seg = re.sub(r"\band\b", "&&", seg)
            seg = re.sub(r"\bor\b", "||", seg)
            seg = re.sub(r"\bnot\b", "!", seg)
            seg = re.sub(r"\bTrue\b", "true", seg)
            seg = re.sub(r"\bFalse\b", "false", seg)
            seg = re.sub(r"\bNone\b", "null", seg)
            parts[i] = seg
        else:
            for i in range(1, len(parts), 2):
                lit = parts[i]
                if lit.startswith("'") and lit.endswith("'"):
                    inner = lit[1:-1].replace('"', '\\"')
                    parts[i] = f'"{inner}"'
        return "".join(parts)

    def _infer_type(self, expr_val):
        """Infiere el tipo Java a partir de la expresión traducida y los tipos conocidos."""
        stripped = expr_val.strip()

        # Quitar cadenas literales para analizar operadores y tokens sin falsos positivos
        without_strings = re.sub(r'"(?:\\.|[^"\\])*"', '""', stripped)

        # 1. Expresiones booleanas explícitas (comparaciones o lógica)
        if (
            re.search(r"(==|!=|<=|>=|&&|\|\|)", without_strings)
            or re.search(r"(?<![<>!=])([<>])(?!=)", without_strings)
            or re.search(r"(?<![=!<>])!(?!=)", without_strings)
        ):
            return "boolean"

        tokens_id = re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", without_strings)
        if tokens_id and all(
            t in self.bool_vars or self.var_types.get(t) == "boolean"
            for t in tokens_id
        ):
            return "boolean"

        # 2. Cadenas de texto
        if re.search(r'"(?:\\.|[^"\\])*"', stripped):
            if not any(
                self.var_types.get(t) in ("int", "double") for t in tokens_id
            ):
                return "String"

        # 3. Punto flotante (literal decimal o variable double)
        has_float_literal = bool(
            re.search(r"(?<![A-Za-z0-9_])[0-9]+\.[0-9]+(?![A-Za-z0-9_])", without_strings)
        )
        has_double_var = any(self.var_types.get(t) == "double" for t in tokens_id)
        if has_float_literal or has_double_var:
            return "double"

        # 4. Entero por defecto
        return "int"

    def _render_block(self, block_ctx):
        """Traduce un nodo 'block' (una sentencia o '{' statement* '}') con indentación."""
        lines = []
        self.indent_level += 1
        stmts = block_ctx.statement() if hasattr(block_ctx, "statement") else []
        if stmts:
            for stmt in stmts:
                rendered = self.visit(stmt)
                if rendered:
                    for subline in rendered.splitlines():
                        lines.append(self.get_indent() + subline)
        self.indent_level -= 1

        if not lines:
            return f"{self.get_indent()}    // bloque vacío"
        return "\n".join(lines)

    def visitProgram(self, ctx):
        self.java_code = []
        self.java_code.append(f"public class {self.class_name} {{")
        self.java_code.append("    public static void main(String[] args) {")

        if hasattr(ctx, "statement") and ctx.statement():
            for stmt in ctx.statement():
                line = self.visit(stmt)
                if line:
                    for subline in line.splitlines():
                        self.java_code.append(self.get_indent() + subline)

        self.java_code.append("    }")
        self.java_code.append("}")
        return "\n".join(self.java_code)

    def visitStatement(self, ctx):
        return self.visitChildren(ctx)

    def visitAssignStmt(self, ctx):
        var_name = ctx.IDENTIFIER().getText()
        raw_expr = ctx.expr().getText()
        expr_val = self._translate_expr(raw_expr)
        inferred = self._infer_type(expr_val)

        if var_name not in self.declared_vars:
            self.declared_vars.add(var_name)
            self.var_types[var_name] = inferred
            if inferred == "boolean":
                self.bool_vars.add(var_name)
            return f"{inferred} {var_name} = {expr_val};"

        current_type = self.var_types.get(var_name, "int")
        if current_type == "int" and inferred == "double":
            # Evita error de compilación al asignar expresión double a variable int ya declarada
            return f"{var_name} = (int) ({expr_val});"

        return f"{var_name} = {expr_val};"

    def visitPrintStmt(self, ctx):
        expr_val = self._translate_expr(ctx.expr().getText())
        return f"System.out.println({expr_val});"

    def visitIfStmt(self, ctx):
        exprs = ctx.expr()
        blocks = ctx.block()
        parts = []

        # Rama principal IF
        cond_if = self._translate_expr(exprs[0].getText())
        body_if = self._render_block(blocks[0])
        parts.append(f"if ({cond_if}) {{\n{body_if}\n{self.get_indent()}}}")

        # Ramas ELIF (si existen)
        num_elif = max(0, len(exprs) - 1)
        for i in range(1, num_elif + 1):
            cond_elif = self._translate_expr(exprs[i].getText())
            body_elif = self._render_block(blocks[i])
            parts.append(
                f" else if ({cond_elif}) {{\n{body_elif}\n{self.get_indent()}}}"
            )

        # Rama ELSE (si hay un bloque adicional tras los IF/ELIF)
        if len(blocks) > len(exprs):
            body_else = self._render_block(blocks[-1])
            parts.append(f" else {{\n{body_else}\n{self.get_indent()}}}")

        return "".join(parts)

    def visitWhileStmt(self, ctx):
        cond = self._translate_expr(ctx.expr().getText())
        body = self._render_block(ctx.block())
        return f"while ({cond}) {{\n{body}\n{self.get_indent()}}}"


def main():
    print("=" * 50)
    print("TRANSPILADOR PYTHON -> JAVA CON ANTLR4")
    print("=" * 50)

    filename = input("Ingresa la ruta del archivo .py o .txt: ").strip().strip('"').strip("'")

    if not os.path.exists(filename):
        print(f"\n❌ Error: No se encontró el archivo '{filename}'")
        return

    print(f"\n📄 Leyendo archivo: {filename}")
    print("-" * 50)

    # 1. Lexer y obtención de Tokens de manera segura
    input_stream = FileStream(filename, encoding="utf-8")
    lexer = PythonSubsetLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    token_stream.fill()

    print("\n=== TOKENS GENERADOS ===")
    for token in token_stream.tokens:
        if token.type != Token.EOF:
            if 0 <= token.type < len(lexer.symbolicNames) and lexer.symbolicNames[token.type]:
                token_name = lexer.symbolicNames[token.type]
            else:
                token_name = f"TOKEN_{token.type}"

            print(f"  Token({token_name}, {repr(token.text)}, line={token.line}, col={token.column})")

    # 2. Parser y Árbol Sintáctico
    parser = PythonSubsetParser(token_stream)
    tree = parser.program()

    # 3. Transpilación a Java
    class_name = os.path.splitext(os.path.basename(filename))[0]
    visitor = JavaTranspilerVisitor(class_name=class_name)
    java_code = visitor.visit(tree)  # Inicio del recorrido con visitor.visit()

    output_filename = filename.replace(".py", ".java").replace(".txt", ".java")
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(java_code)

    print(f"\n✅ CÓDIGO JAVA GENERADO EXITOSAMENTE")
    print(f"📁 Archivo: {output_filename}")
    print("\n=== CÓDIGO JAVA GENERADO ===")
    print("-" * 50)
    print(java_code)
    print("-" * 50)

    # 4. Imprimir Árbol Sintáctico en Consola
    print("\n=== ÁRBOL SINTÁCTICO GENERADO ===")
    print("-" * 50)
    print_tree(tree, parser)
    print("-" * 50)

    # 5. Generar Imagen PNG del Árbol Sintáctico
    generate_tree_png(tree, parser, output_filename="arbol_sintactico")


if __name__ == "__main__":
    main()
