#from ..Utils import SystemTime
from Utils import SystemTime
import os

LogLevel={1:"Info", 2:"Debug", 3:"Warning", 4:"Error"}
LogType={"Info":1, "Debug":2, "Warning":3, "Error":4}

def AddLog(Level: int, Message: str, *args):
	if Level < 1:
		return
	
	lvStr = LogLevel[Level]
	timeStr = SystemTime.GetUTCTimeString()
	logStr = Message
	if args:
		logStr = Message.format(*args)
	
	OutPut = f"[{lvStr}] [{timeStr}]: [{logStr}]"
	print(OutPut)
	return OutPut

def Log(Msg: str, *args):
	AddLog(1, Msg, *args)
	
def LogDebug(Msg: str, *args):
	AddLog(2, Msg, *args)
	
def LogWarning(Msg: str, *args):
	AddLog(3, Msg, *args)
	
def LogError(Msg: str, *args):
	AddLog(4, Msg, *args)