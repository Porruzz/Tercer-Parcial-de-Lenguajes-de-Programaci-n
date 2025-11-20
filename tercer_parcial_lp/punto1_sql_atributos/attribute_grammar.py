#!/usr/bin/env python3

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class ReglaProduccion:
    cabeza: str
    cuerpo: List[str]

    def __str__(self) -> str:
        if self.cuerpo:
            return f"{self.cabeza} ::= " + " ".join(self.cuerpo)
        return f"{self.cabeza} ::= ε"


@dataclass
class ReglaSemantica:
    destino: str
    expresion: str

    def __str__(self) -> str:
        return f"{self.destino} := {self.expresion}"


@dataclass
class GramaticaAtributos:
    no_terminales: List[str]
    terminales: List[str]
    producciones: List[ReglaProduccion] = field(default_factory=list)
    atributos: Dict[str, List[str]] = field(default_factory=dict)
    reglas_semanticas: Dict[str, List[ReglaSemantica]] = field(default_factory=dict)

    def agregar_produccion(self, cabeza: str, cuerpo: List[str]) -> None:
        self.producciones.append(ReglaProduccion(cabeza, cuerpo))

    def agregar_atributo(self, simbolo: str, nombre_attr: str) -> None:
        self.atributos.setdefault(simbolo, []).append(nombre_attr)

    def agregar_regla_semantica(self, cabeza: str, regla: ReglaSemantica) -> None:
        self.reglas_semanticas.setdefault(cabeza, []).append(regla)

    def como_texto(self) -> str:
        lineas: List[str] = []

        lineas.append("=== Gramática de atributos para mini-lenguaje SQL ===\n")

        lineas.append("No terminales:")
        lineas.append("  " + ", ".join(self.no_terminales) + "\n")

        lineas.append("Terminales:")
        lineas.append("  " + ", ".join(self.terminales) + "\n")

        lineas.append("Producciones:")
        for p in self.producciones:
            lineas.append("  " + str(p))
        lineas.append("")

        lineas.append("Atributos por símbolo:")
        for simb, attrs in self.atributos.items():
            lineas.append(f"  {simb}: " + ", ".join(attrs))
        lineas.append("")

        lineas.append("Reglas semánticas (ejemplos):")
        for cabeza, reglas in self.reglas_semanticas.items():
            lineas.append(f"  -- {cabeza}")
            for r in reglas:
                lineas.append("     " + str(r))
        lineas.append("")

        return "\n".join(lineas)


def construir_gramatica_sql() -> GramaticaAtributos:
    """
    Mini lenguaje SQL con los comandos:
    SELECT, INSERT INTO, UPDATE, DELETE, CREATE DATABASE,
    ALTER DATABASE, CREATE TABLE, ALTER TABLE, DROP TABLE,
    CREATE INDEX, DROP INDEX.
    """

    no_terminales = [
        "Programa", "ListaSentencias", "Sentencia",
        "Select", "Insert", "Update", "Delete",
        "CreateDB", "AlterDB",
        "CreateTable", "AlterTable", "DropTable",
        "CreateIndex", "DropIndex",
        "ListaCampos", "ListaAsignaciones",
        "OptWhere", "Condicion", "ExprComparacion",
        "Valor", "ListaValores", "ListaColumnas",
        "DefColumna"
    ]

    terminales = [
        "SELECT", "UPDATE", "DELETE", "INSERT", "INTO",
        "CREATE", "ALTER", "DROP", "DATABASE", "TABLE",
        "INDEX", "ON",
        "FROM", "WHERE", "SET", "VALUES",
        "AND", "OR",
        "ID", "NUM", "STR",
        "(", ")", ",", "=", ";"
    ]

    g = GramaticaAtributos(no_terminales=no_terminales, terminales=terminales)

    # --- Producciones sintácticas ---

    g.agregar_produccion("Programa", ["ListaSentencias"])

    g.agregar_produccion("ListaSentencias", ["Sentencia", ";", "ListaSentencias"])
    g.agregar_produccion("ListaSentencias", ["Sentencia", ";"])

    g.agregar_produccion("Sentencia", ["Select"])
    g.agregar_produccion("Sentencia", ["Insert"])
    g.agregar_produccion("Sentencia", ["Update"])
    g.agregar_produccion("Sentencia", ["Delete"])
    g.agregar_produccion("Sentencia", ["CreateDB"])
    g.agregar_produccion("Sentencia", ["AlterDB"])
    g.agregar_produccion("Sentencia", ["CreateTable"])
    g.agregar_produccion("Sentencia", ["AlterTable"])
    g.agregar_produccion("Sentencia", ["DropTable"])
    g.agregar_produccion("Sentencia", ["CreateIndex"])
    g.agregar_produccion("Sentencia", ["DropIndex"])

    # CRUD clásico sobre datos
    g.agregar_produccion("Select", ["SELECT", "ListaCampos", "FROM", "ID", "OptWhere"])
    g.agregar_produccion(
        "Insert",
        ["INSERT", "INTO", "ID", "(", "ListaCampos", ")", "VALUES", "(", "ListaValores", ")"]
    )
    g.agregar_produccion(
        "Update",
        ["UPDATE", "ID", "SET", "ListaAsignaciones", "OptWhere"]
    )
    g.agregar_produccion(
        "Delete",
        ["DELETE", "FROM", "ID", "OptWhere"]
    )

    # Comandos de base de datos / tablas / índices
    g.agregar_produccion("CreateDB", ["CREATE", "DATABASE", "ID"])
    g.agregar_produccion("AlterDB", ["ALTER", "DATABASE", "ID"])
    g.agregar_produccion(
        "CreateTable",
        ["CREATE", "TABLE", "ID", "(", "ListaColumnas", ")"]
    )
    g.agregar_produccion(
        "AlterTable",
        ["ALTER", "TABLE", "ID", "DefColumna"]
    )
    g.agregar_produccion(
        "DropTable",
        ["DROP", "TABLE", "ID"]
    )
    g.agregar_produccion(
        "CreateIndex",
        ["CREATE", "INDEX", "ID", "ON", "ID", "(", "ListaCampos", ")"]
    )
    g.agregar_produccion(
        "DropIndex",
        ["DROP", "INDEX", "ID"]
    )

    # Listas y expresiones
    g.agregar_produccion("ListaCampos", ["ID"])
    g.agregar_produccion("ListaCampos", ["ID", ",", "ListaCampos"])

    g.agregar_produccion("OptWhere", ["WHERE", "Condicion"])
    g.agregar_produccion("OptWhere", [])  # ε

    g.agregar_produccion("Condicion", ["ExprComparacion"])
    g.agregar_produccion("Condicion", ["Condicion", "AND", "Condicion"])
    g.agregar_produccion("Condicion", ["Condicion", "OR", "Condicion"])

    g.agregar_produccion("ExprComparacion", ["ID", "=", "Valor"])

    g.agregar_produccion("Valor", ["NUM"])
    g.agregar_produccion("Valor", ["STR"])

    g.agregar_produccion("ListaValores", ["Valor"])
    g.agregar_produccion("ListaValores", ["Valor", ",", "ListaValores"])

    g.agregar_produccion("ListaAsignaciones", ["ID", "=", "Valor"])
    g.agregar_produccion("ListaAsignaciones", ["ID", "=", "Valor", ",", "ListaAsignaciones"])

    g.agregar_produccion("ListaColumnas", ["DefColumna"])
    g.agregar_produccion("ListaColumnas", ["DefColumna", ",", "ListaColumnas"])

    g.agregar_produccion("DefColumna", ["ID", "ID"])   # nombre + tipo (ej: edad INT)

    # --- Atributos ---

    g.agregar_atributo("Programa", "env")          # entorno global
    g.agregar_atributo("Sentencia", "sql")         # cadena con el SQL
    g.agregar_atributo("Sentencia", "ok")          # verificación semántica

    for nt in [
        "Select", "Insert", "Update", "Delete",
        "CreateDB", "AlterDB", "CreateTable",
        "AlterTable", "DropTable", "CreateIndex", "DropIndex",
        "ListaCampos", "OptWhere", "Condicion",
        "ExprComparacion", "ListaValores", "ListaAsignaciones",
        "ListaColumnas", "DefColumna", "Valor"
    ]:
        g.agregar_atributo(nt, "sql")
        g.agregar_atributo(nt, "ok")

    g.agregar_atributo("ID", "lexema")
    g.agregar_atributo("NUM", "valor")
    g.agregar_atributo("STR", "valor")
    g.agregar_atributo("Valor", "tipo")

    # --- Reglas semánticas de ejemplo ---

    g.agregar_regla_semantica(
        "Select",
        ReglaSemantica(
            "Select.sql",
            "\"SELECT \" || ListaCampos.sql || \" FROM \" || ID.lexema || OptWhere.sql"
        )
    )

    g.agregar_regla_semantica(
        "Select",
        ReglaSemantica(
            "Select.ok",
            "TablaExiste(ID.lexema, Programa.env) ∧ ListaCampos.ok ∧ OptWhere.ok"
        )
    )

    g.agregar_regla_semantica(
        "Insert",
        ReglaSemantica(
            "Insert.sql",
            "\"INSERT INTO \" || ID.lexema || \"(\" || ListaCampos.sql || \") VALUES(\" || ListaValores.sql || \")\""
        )
    )

    g.agregar_regla_semantica(
        "Update",
        ReglaSemantica(
            "Update.sql",
            "\"UPDATE \" || ID.lexema || \" SET \" || ListaAsignaciones.sql || OptWhere.sql"
        )
    )

    g.agregar_regla_semantica(
        "ExprComparacion",
        ReglaSemantica(
            "ExprComparacion.ok",
            "CampoExiste(ID.lexema, Programa.env) ∧ TipoDe(ID.lexema, Programa.env) == Valor.tipo"
        )
    )

    g.agregar_regla_semantica(
        "CreateTable",
        ReglaSemantica(
            "CreateTable.sql",
            "\"CREATE TABLE \" || ID.lexema || \"(\" || ListaColumnas.sql || \")\""
        )
    )

    return g


def main() -> None:
    g = construir_gramatica_sql()
    print(g.como_texto())


if __name__ == "__main__":
    main()
