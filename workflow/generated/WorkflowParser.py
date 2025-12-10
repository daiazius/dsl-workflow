# Generated from /home/me/dev/projects/dsl-workflow/grammar/Workflow.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,15,91,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,1,0,5,0,22,8,0,10,0,12,0,25,9,0,1,0,4,
        0,28,8,0,11,0,12,0,29,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,2,1,2,1,2,1,
        2,4,2,43,8,2,11,2,12,2,44,1,2,1,2,1,3,1,3,1,3,1,3,5,3,53,8,3,10,
        3,12,3,56,9,3,1,3,1,3,1,4,1,4,1,4,3,4,63,8,4,1,5,1,5,1,5,1,6,1,6,
        1,6,1,6,4,6,72,8,6,11,6,12,6,73,1,6,1,6,1,7,1,7,1,7,1,8,1,8,1,8,
        5,8,84,8,8,10,8,12,8,87,9,8,1,9,1,9,1,9,0,0,10,0,2,4,6,8,10,12,14,
        16,18,0,0,88,0,23,1,0,0,0,2,33,1,0,0,0,4,38,1,0,0,0,6,48,1,0,0,0,
        8,62,1,0,0,0,10,64,1,0,0,0,12,67,1,0,0,0,14,77,1,0,0,0,16,80,1,0,
        0,0,18,88,1,0,0,0,20,22,3,2,1,0,21,20,1,0,0,0,22,25,1,0,0,0,23,21,
        1,0,0,0,23,24,1,0,0,0,24,27,1,0,0,0,25,23,1,0,0,0,26,28,3,4,2,0,
        27,26,1,0,0,0,28,29,1,0,0,0,29,27,1,0,0,0,29,30,1,0,0,0,30,31,1,
        0,0,0,31,32,5,0,0,1,32,1,1,0,0,0,33,34,5,6,0,0,34,35,5,7,0,0,35,
        36,5,12,0,0,36,37,3,18,9,0,37,3,1,0,0,0,38,39,5,1,0,0,39,40,5,7,
        0,0,40,42,5,9,0,0,41,43,3,6,3,0,42,41,1,0,0,0,43,44,1,0,0,0,44,42,
        1,0,0,0,44,45,1,0,0,0,45,46,1,0,0,0,46,47,5,10,0,0,47,5,1,0,0,0,
        48,49,5,2,0,0,49,50,5,7,0,0,50,54,5,9,0,0,51,53,3,8,4,0,52,51,1,
        0,0,0,53,56,1,0,0,0,54,52,1,0,0,0,54,55,1,0,0,0,55,57,1,0,0,0,56,
        54,1,0,0,0,57,58,5,10,0,0,58,7,1,0,0,0,59,63,3,10,5,0,60,63,3,14,
        7,0,61,63,3,12,6,0,62,59,1,0,0,0,62,60,1,0,0,0,62,61,1,0,0,0,63,
        9,1,0,0,0,64,65,5,3,0,0,65,66,3,18,9,0,66,11,1,0,0,0,67,68,5,5,0,
        0,68,69,5,7,0,0,69,71,5,9,0,0,70,72,3,10,5,0,71,70,1,0,0,0,72,73,
        1,0,0,0,73,71,1,0,0,0,73,74,1,0,0,0,74,75,1,0,0,0,75,76,5,10,0,0,
        76,13,1,0,0,0,77,78,5,4,0,0,78,79,3,16,8,0,79,15,1,0,0,0,80,85,5,
        7,0,0,81,82,5,11,0,0,82,84,5,7,0,0,83,81,1,0,0,0,84,87,1,0,0,0,85,
        83,1,0,0,0,85,86,1,0,0,0,86,17,1,0,0,0,87,85,1,0,0,0,88,89,5,8,0,
        0,89,19,1,0,0,0,7,23,29,44,54,62,73,85
    ]

class WorkflowParser ( Parser ):

    grammarFileName = "Workflow.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'workflow'", "'step'", "'run'", "'depends'", 
                     "'only_if'", "'var'", "<INVALID>", "<INVALID>", "'{'", 
                     "'}'", "','", "'='" ]

    symbolicNames = [ "<INVALID>", "WORKFLOW", "STEP", "RUN", "DEPENDS", 
                      "ONLY_IF", "VAR", "IDENT", "STRING", "LBRACE", "RBRACE", 
                      "COMMA", "ASSIGN", "WS", "LINE_COMMENT", "BLOCK_COMMENT" ]

    RULE_workflowFile = 0
    RULE_globalVarDecl = 1
    RULE_workflowDecl = 2
    RULE_stepDecl = 3
    RULE_stepStmt = 4
    RULE_runStmt = 5
    RULE_conditionalStmt = 6
    RULE_dependsStmt = 7
    RULE_identList = 8
    RULE_stringLiteral = 9

    ruleNames =  [ "workflowFile", "globalVarDecl", "workflowDecl", "stepDecl", 
                   "stepStmt", "runStmt", "conditionalStmt", "dependsStmt", 
                   "identList", "stringLiteral" ]

    EOF = Token.EOF
    WORKFLOW=1
    STEP=2
    RUN=3
    DEPENDS=4
    ONLY_IF=5
    VAR=6
    IDENT=7
    STRING=8
    LBRACE=9
    RBRACE=10
    COMMA=11
    ASSIGN=12
    WS=13
    LINE_COMMENT=14
    BLOCK_COMMENT=15

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class WorkflowFileContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(WorkflowParser.EOF, 0)

        def globalVarDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WorkflowParser.GlobalVarDeclContext)
            else:
                return self.getTypedRuleContext(WorkflowParser.GlobalVarDeclContext,i)


        def workflowDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WorkflowParser.WorkflowDeclContext)
            else:
                return self.getTypedRuleContext(WorkflowParser.WorkflowDeclContext,i)


        def getRuleIndex(self):
            return WorkflowParser.RULE_workflowFile

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWorkflowFile" ):
                listener.enterWorkflowFile(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWorkflowFile" ):
                listener.exitWorkflowFile(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWorkflowFile" ):
                return visitor.visitWorkflowFile(self)
            else:
                return visitor.visitChildren(self)




    def workflowFile(self):

        localctx = WorkflowParser.WorkflowFileContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_workflowFile)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 23
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==6:
                self.state = 20
                self.globalVarDecl()
                self.state = 25
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 27 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 26
                self.workflowDecl()
                self.state = 29 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1):
                    break

            self.state = 31
            self.match(WorkflowParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GlobalVarDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VAR(self):
            return self.getToken(WorkflowParser.VAR, 0)

        def IDENT(self):
            return self.getToken(WorkflowParser.IDENT, 0)

        def ASSIGN(self):
            return self.getToken(WorkflowParser.ASSIGN, 0)

        def stringLiteral(self):
            return self.getTypedRuleContext(WorkflowParser.StringLiteralContext,0)


        def getRuleIndex(self):
            return WorkflowParser.RULE_globalVarDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGlobalVarDecl" ):
                listener.enterGlobalVarDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGlobalVarDecl" ):
                listener.exitGlobalVarDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGlobalVarDecl" ):
                return visitor.visitGlobalVarDecl(self)
            else:
                return visitor.visitChildren(self)




    def globalVarDecl(self):

        localctx = WorkflowParser.GlobalVarDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_globalVarDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 33
            self.match(WorkflowParser.VAR)
            self.state = 34
            self.match(WorkflowParser.IDENT)
            self.state = 35
            self.match(WorkflowParser.ASSIGN)
            self.state = 36
            self.stringLiteral()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORKFLOW(self):
            return self.getToken(WorkflowParser.WORKFLOW, 0)

        def IDENT(self):
            return self.getToken(WorkflowParser.IDENT, 0)

        def LBRACE(self):
            return self.getToken(WorkflowParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(WorkflowParser.RBRACE, 0)

        def stepDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WorkflowParser.StepDeclContext)
            else:
                return self.getTypedRuleContext(WorkflowParser.StepDeclContext,i)


        def getRuleIndex(self):
            return WorkflowParser.RULE_workflowDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWorkflowDecl" ):
                listener.enterWorkflowDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWorkflowDecl" ):
                listener.exitWorkflowDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWorkflowDecl" ):
                return visitor.visitWorkflowDecl(self)
            else:
                return visitor.visitChildren(self)




    def workflowDecl(self):

        localctx = WorkflowParser.WorkflowDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_workflowDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 38
            self.match(WorkflowParser.WORKFLOW)
            self.state = 39
            self.match(WorkflowParser.IDENT)
            self.state = 40
            self.match(WorkflowParser.LBRACE)
            self.state = 42 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 41
                self.stepDecl()
                self.state = 44 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==2):
                    break

            self.state = 46
            self.match(WorkflowParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StepDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STEP(self):
            return self.getToken(WorkflowParser.STEP, 0)

        def IDENT(self):
            return self.getToken(WorkflowParser.IDENT, 0)

        def LBRACE(self):
            return self.getToken(WorkflowParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(WorkflowParser.RBRACE, 0)

        def stepStmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WorkflowParser.StepStmtContext)
            else:
                return self.getTypedRuleContext(WorkflowParser.StepStmtContext,i)


        def getRuleIndex(self):
            return WorkflowParser.RULE_stepDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStepDecl" ):
                listener.enterStepDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStepDecl" ):
                listener.exitStepDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStepDecl" ):
                return visitor.visitStepDecl(self)
            else:
                return visitor.visitChildren(self)




    def stepDecl(self):

        localctx = WorkflowParser.StepDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_stepDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 48
            self.match(WorkflowParser.STEP)
            self.state = 49
            self.match(WorkflowParser.IDENT)
            self.state = 50
            self.match(WorkflowParser.LBRACE)
            self.state = 54
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 56) != 0):
                self.state = 51
                self.stepStmt()
                self.state = 56
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 57
            self.match(WorkflowParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StepStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def runStmt(self):
            return self.getTypedRuleContext(WorkflowParser.RunStmtContext,0)


        def dependsStmt(self):
            return self.getTypedRuleContext(WorkflowParser.DependsStmtContext,0)


        def conditionalStmt(self):
            return self.getTypedRuleContext(WorkflowParser.ConditionalStmtContext,0)


        def getRuleIndex(self):
            return WorkflowParser.RULE_stepStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStepStmt" ):
                listener.enterStepStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStepStmt" ):
                listener.exitStepStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStepStmt" ):
                return visitor.visitStepStmt(self)
            else:
                return visitor.visitChildren(self)




    def stepStmt(self):

        localctx = WorkflowParser.StepStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_stepStmt)
        try:
            self.state = 62
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 59
                self.runStmt()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 60
                self.dependsStmt()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 61
                self.conditionalStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RunStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RUN(self):
            return self.getToken(WorkflowParser.RUN, 0)

        def stringLiteral(self):
            return self.getTypedRuleContext(WorkflowParser.StringLiteralContext,0)


        def getRuleIndex(self):
            return WorkflowParser.RULE_runStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRunStmt" ):
                listener.enterRunStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRunStmt" ):
                listener.exitRunStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRunStmt" ):
                return visitor.visitRunStmt(self)
            else:
                return visitor.visitChildren(self)




    def runStmt(self):

        localctx = WorkflowParser.RunStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_runStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.match(WorkflowParser.RUN)
            self.state = 65
            self.stringLiteral()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionalStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ONLY_IF(self):
            return self.getToken(WorkflowParser.ONLY_IF, 0)

        def IDENT(self):
            return self.getToken(WorkflowParser.IDENT, 0)

        def LBRACE(self):
            return self.getToken(WorkflowParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(WorkflowParser.RBRACE, 0)

        def runStmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WorkflowParser.RunStmtContext)
            else:
                return self.getTypedRuleContext(WorkflowParser.RunStmtContext,i)


        def getRuleIndex(self):
            return WorkflowParser.RULE_conditionalStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionalStmt" ):
                listener.enterConditionalStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionalStmt" ):
                listener.exitConditionalStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionalStmt" ):
                return visitor.visitConditionalStmt(self)
            else:
                return visitor.visitChildren(self)




    def conditionalStmt(self):

        localctx = WorkflowParser.ConditionalStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_conditionalStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 67
            self.match(WorkflowParser.ONLY_IF)
            self.state = 68
            self.match(WorkflowParser.IDENT)
            self.state = 69
            self.match(WorkflowParser.LBRACE)
            self.state = 71 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 70
                self.runStmt()
                self.state = 73 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==3):
                    break

            self.state = 75
            self.match(WorkflowParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DependsStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DEPENDS(self):
            return self.getToken(WorkflowParser.DEPENDS, 0)

        def identList(self):
            return self.getTypedRuleContext(WorkflowParser.IdentListContext,0)


        def getRuleIndex(self):
            return WorkflowParser.RULE_dependsStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDependsStmt" ):
                listener.enterDependsStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDependsStmt" ):
                listener.exitDependsStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDependsStmt" ):
                return visitor.visitDependsStmt(self)
            else:
                return visitor.visitChildren(self)




    def dependsStmt(self):

        localctx = WorkflowParser.DependsStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_dependsStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 77
            self.match(WorkflowParser.DEPENDS)
            self.state = 78
            self.identList()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(WorkflowParser.IDENT)
            else:
                return self.getToken(WorkflowParser.IDENT, i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(WorkflowParser.COMMA)
            else:
                return self.getToken(WorkflowParser.COMMA, i)

        def getRuleIndex(self):
            return WorkflowParser.RULE_identList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentList" ):
                listener.enterIdentList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentList" ):
                listener.exitIdentList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentList" ):
                return visitor.visitIdentList(self)
            else:
                return visitor.visitChildren(self)




    def identList(self):

        localctx = WorkflowParser.IdentListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_identList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 80
            self.match(WorkflowParser.IDENT)
            self.state = 85
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 81
                self.match(WorkflowParser.COMMA)
                self.state = 82
                self.match(WorkflowParser.IDENT)
                self.state = 87
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StringLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(WorkflowParser.STRING, 0)

        def getRuleIndex(self):
            return WorkflowParser.RULE_stringLiteral

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStringLiteral" ):
                listener.enterStringLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStringLiteral" ):
                listener.exitStringLiteral(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringLiteral" ):
                return visitor.visitStringLiteral(self)
            else:
                return visitor.visitChildren(self)




    def stringLiteral(self):

        localctx = WorkflowParser.StringLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_stringLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 88
            self.match(WorkflowParser.STRING)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





