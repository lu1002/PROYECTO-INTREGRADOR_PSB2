# Generated from PythonSubset.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PythonSubsetParser import PythonSubsetParser
else:
    from PythonSubsetParser import PythonSubsetParser

# This class defines a complete listener for a parse tree produced by PythonSubsetParser.
class PythonSubsetListener(ParseTreeListener):

    # Enter a parse tree produced by PythonSubsetParser#program.
    def enterProgram(self, ctx:PythonSubsetParser.ProgramContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#program.
    def exitProgram(self, ctx:PythonSubsetParser.ProgramContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#statement.
    def enterStatement(self, ctx:PythonSubsetParser.StatementContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#statement.
    def exitStatement(self, ctx:PythonSubsetParser.StatementContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#printStmt.
    def enterPrintStmt(self, ctx:PythonSubsetParser.PrintStmtContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#printStmt.
    def exitPrintStmt(self, ctx:PythonSubsetParser.PrintStmtContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#ifStmt.
    def enterIfStmt(self, ctx:PythonSubsetParser.IfStmtContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#ifStmt.
    def exitIfStmt(self, ctx:PythonSubsetParser.IfStmtContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#whileStmt.
    def enterWhileStmt(self, ctx:PythonSubsetParser.WhileStmtContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#whileStmt.
    def exitWhileStmt(self, ctx:PythonSubsetParser.WhileStmtContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#assignStmt.
    def enterAssignStmt(self, ctx:PythonSubsetParser.AssignStmtContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#assignStmt.
    def exitAssignStmt(self, ctx:PythonSubsetParser.AssignStmtContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#block.
    def enterBlock(self, ctx:PythonSubsetParser.BlockContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#block.
    def exitBlock(self, ctx:PythonSubsetParser.BlockContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#MultDivExpr.
    def enterMultDivExpr(self, ctx:PythonSubsetParser.MultDivExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#MultDivExpr.
    def exitMultDivExpr(self, ctx:PythonSubsetParser.MultDivExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#StringExpr.
    def enterStringExpr(self, ctx:PythonSubsetParser.StringExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#StringExpr.
    def exitStringExpr(self, ctx:PythonSubsetParser.StringExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#BoolExpr.
    def enterBoolExpr(self, ctx:PythonSubsetParser.BoolExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#BoolExpr.
    def exitBoolExpr(self, ctx:PythonSubsetParser.BoolExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#IdExpr.
    def enterIdExpr(self, ctx:PythonSubsetParser.IdExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#IdExpr.
    def exitIdExpr(self, ctx:PythonSubsetParser.IdExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#NumExpr.
    def enterNumExpr(self, ctx:PythonSubsetParser.NumExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#NumExpr.
    def exitNumExpr(self, ctx:PythonSubsetParser.NumExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#NoneExpr.
    def enterNoneExpr(self, ctx:PythonSubsetParser.NoneExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#NoneExpr.
    def exitNoneExpr(self, ctx:PythonSubsetParser.NoneExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#CompExpr.
    def enterCompExpr(self, ctx:PythonSubsetParser.CompExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#CompExpr.
    def exitCompExpr(self, ctx:PythonSubsetParser.CompExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#NotExpr.
    def enterNotExpr(self, ctx:PythonSubsetParser.NotExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#NotExpr.
    def exitNotExpr(self, ctx:PythonSubsetParser.NotExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#ParenExpr.
    def enterParenExpr(self, ctx:PythonSubsetParser.ParenExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#ParenExpr.
    def exitParenExpr(self, ctx:PythonSubsetParser.ParenExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#LogicalExpr.
    def enterLogicalExpr(self, ctx:PythonSubsetParser.LogicalExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#LogicalExpr.
    def exitLogicalExpr(self, ctx:PythonSubsetParser.LogicalExprContext):
        pass


    # Enter a parse tree produced by PythonSubsetParser#AddSubExpr.
    def enterAddSubExpr(self, ctx:PythonSubsetParser.AddSubExprContext):
        pass

    # Exit a parse tree produced by PythonSubsetParser#AddSubExpr.
    def exitAddSubExpr(self, ctx:PythonSubsetParser.AddSubExprContext):
        pass



del PythonSubsetParser