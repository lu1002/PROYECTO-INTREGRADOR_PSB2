# Generated from PythonSubset.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PythonSubsetParser import PythonSubsetParser
else:
    from PythonSubsetParser import PythonSubsetParser

# This class defines a complete generic visitor for a parse tree produced by PythonSubsetParser.

class PythonSubsetVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PythonSubsetParser#program.
    def visitProgram(self, ctx:PythonSubsetParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#statement.
    def visitStatement(self, ctx:PythonSubsetParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#printStmt.
    def visitPrintStmt(self, ctx:PythonSubsetParser.PrintStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#ifStmt.
    def visitIfStmt(self, ctx:PythonSubsetParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#whileStmt.
    def visitWhileStmt(self, ctx:PythonSubsetParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#assignStmt.
    def visitAssignStmt(self, ctx:PythonSubsetParser.AssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#block.
    def visitBlock(self, ctx:PythonSubsetParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#MultDivExpr.
    def visitMultDivExpr(self, ctx:PythonSubsetParser.MultDivExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#StringExpr.
    def visitStringExpr(self, ctx:PythonSubsetParser.StringExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#BoolExpr.
    def visitBoolExpr(self, ctx:PythonSubsetParser.BoolExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#IdExpr.
    def visitIdExpr(self, ctx:PythonSubsetParser.IdExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#NumExpr.
    def visitNumExpr(self, ctx:PythonSubsetParser.NumExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#NoneExpr.
    def visitNoneExpr(self, ctx:PythonSubsetParser.NoneExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#CompExpr.
    def visitCompExpr(self, ctx:PythonSubsetParser.CompExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#NotExpr.
    def visitNotExpr(self, ctx:PythonSubsetParser.NotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#ParenExpr.
    def visitParenExpr(self, ctx:PythonSubsetParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#LogicalExpr.
    def visitLogicalExpr(self, ctx:PythonSubsetParser.LogicalExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PythonSubsetParser#AddSubExpr.
    def visitAddSubExpr(self, ctx:PythonSubsetParser.AddSubExprContext):
        return self.visitChildren(ctx)



del PythonSubsetParser