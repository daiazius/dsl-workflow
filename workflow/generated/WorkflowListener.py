# Generated from /home/me/dev/projects/dsl-workflow/grammar/Workflow.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .WorkflowParser import WorkflowParser
else:
    from WorkflowParser import WorkflowParser

# This class defines a complete listener for a parse tree produced by WorkflowParser.
class WorkflowListener(ParseTreeListener):

    # Enter a parse tree produced by WorkflowParser#workflowFile.
    def enterWorkflowFile(self, ctx:WorkflowParser.WorkflowFileContext):
        pass

    # Exit a parse tree produced by WorkflowParser#workflowFile.
    def exitWorkflowFile(self, ctx:WorkflowParser.WorkflowFileContext):
        pass


    # Enter a parse tree produced by WorkflowParser#globalVarDecl.
    def enterGlobalVarDecl(self, ctx:WorkflowParser.GlobalVarDeclContext):
        pass

    # Exit a parse tree produced by WorkflowParser#globalVarDecl.
    def exitGlobalVarDecl(self, ctx:WorkflowParser.GlobalVarDeclContext):
        pass


    # Enter a parse tree produced by WorkflowParser#workflowDecl.
    def enterWorkflowDecl(self, ctx:WorkflowParser.WorkflowDeclContext):
        pass

    # Exit a parse tree produced by WorkflowParser#workflowDecl.
    def exitWorkflowDecl(self, ctx:WorkflowParser.WorkflowDeclContext):
        pass


    # Enter a parse tree produced by WorkflowParser#stepDecl.
    def enterStepDecl(self, ctx:WorkflowParser.StepDeclContext):
        pass

    # Exit a parse tree produced by WorkflowParser#stepDecl.
    def exitStepDecl(self, ctx:WorkflowParser.StepDeclContext):
        pass


    # Enter a parse tree produced by WorkflowParser#stepStmt.
    def enterStepStmt(self, ctx:WorkflowParser.StepStmtContext):
        pass

    # Exit a parse tree produced by WorkflowParser#stepStmt.
    def exitStepStmt(self, ctx:WorkflowParser.StepStmtContext):
        pass


    # Enter a parse tree produced by WorkflowParser#runStmt.
    def enterRunStmt(self, ctx:WorkflowParser.RunStmtContext):
        pass

    # Exit a parse tree produced by WorkflowParser#runStmt.
    def exitRunStmt(self, ctx:WorkflowParser.RunStmtContext):
        pass


    # Enter a parse tree produced by WorkflowParser#conditionalStmt.
    def enterConditionalStmt(self, ctx:WorkflowParser.ConditionalStmtContext):
        pass

    # Exit a parse tree produced by WorkflowParser#conditionalStmt.
    def exitConditionalStmt(self, ctx:WorkflowParser.ConditionalStmtContext):
        pass


    # Enter a parse tree produced by WorkflowParser#dependsStmt.
    def enterDependsStmt(self, ctx:WorkflowParser.DependsStmtContext):
        pass

    # Exit a parse tree produced by WorkflowParser#dependsStmt.
    def exitDependsStmt(self, ctx:WorkflowParser.DependsStmtContext):
        pass


    # Enter a parse tree produced by WorkflowParser#identList.
    def enterIdentList(self, ctx:WorkflowParser.IdentListContext):
        pass

    # Exit a parse tree produced by WorkflowParser#identList.
    def exitIdentList(self, ctx:WorkflowParser.IdentListContext):
        pass


    # Enter a parse tree produced by WorkflowParser#stringLiteral.
    def enterStringLiteral(self, ctx:WorkflowParser.StringLiteralContext):
        pass

    # Exit a parse tree produced by WorkflowParser#stringLiteral.
    def exitStringLiteral(self, ctx:WorkflowParser.StringLiteralContext):
        pass



del WorkflowParser