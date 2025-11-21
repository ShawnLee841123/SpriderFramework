import os
import requests
from FileOperator import SFLog
from Utils import QueueNodeBase

SFLog.Log("aaaa")
SFLog.LogDebug("bbbb")
SFLog.LogWarning("cccc")
testStr = "test"
SFLog.LogError(f"dddd {testStr}")

def AddLog(inMessage: str):
	SFLog.LogDebug(inMessage)
	
nodeBase = QueueNodeBase.SFQueueNodeBase()
nodeBase.cbPtr = AddLog
nodeBase.SetData(1, "Node test")

value = nodeBase.GetData()
SFLog.Log(value)

#FileOperator.SFLog.Log("aaaa")
#FileOperator.SFLog.Debug("bbbb")
#FileOperator.SFLog.Warning("cccc")
#FileOperator.SFLog.Error("dddd")


