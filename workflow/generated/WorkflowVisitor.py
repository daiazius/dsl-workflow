# Generated from /home/me/dev/projects/dsl-workflow/grammar/Workflow.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .WorkflowParser import WorkflowParser
else:
    from WorkflowParser import WorkflowParser

# This class defines a complete generic visitor for a parse tree produced by WorkflowParser.

class WorkflowVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by WorkflowParser#workflowFile.
    def visitWorkflowFile(self, ctx:WorkflowParser.WorkflowFileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#globalVarDecl.
    def visitGlobalVarDecl(self, ctx:WorkflowParser.GlobalVarDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#workflowDecl.
    def visitWorkflowDecl(self, ctx:WorkflowParser.WorkflowDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#stepDecl.
    def visitStepDecl(self, ctx:WorkflowParser.StepDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#stepStmt.
    def visitStepStmt(self, ctx:WorkflowParser.StepStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#runStmt.
    def visitRunStmt(self, ctx:WorkflowParser.RunStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#conditionalStmt.
    def visitConditionalStmt(self, ctx:WorkflowParser.ConditionalStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#dependsStmt.
    def visitDependsStmt(self, ctx:WorkflowParser.DependsStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#identList.
    def visitIdentList(self, ctx:WorkflowParser.IdentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WorkflowParser#stringLiteral.
    def visitStringLiteral(self, ctx:WorkflowParser.StringLiteralContext):
        return self.visitChildren(ctx)



del WorkflowParser