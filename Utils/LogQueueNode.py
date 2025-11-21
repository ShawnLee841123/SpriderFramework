import QueueNodeBase
from FileOperator import SFLog

class SFLogQueueNode(QueueNodeBase.SFQueueNodeBase):
	
	logLv = 0
	def __init__(self):
		super(SFLogQueueNode, self).__init__()
		self.logLv = 0
		self.cbPtr = None
	
	def __del__(self):
		self.cbPtr = None
		super().__del__(self)
	
	def LogInfo(self, InMsg: str):
		self.logLv = SFLog.LogType["Info"]
		self.value = InMsg
		
	def LogDebug(self, InMsg: str):
		self.logLv = SFLog.LogType["Debug"]
		self.value = InMsg
		
	def LogWarning(self, InMsg: str):
		self.logLv = SFLog.LogType["Warning"]
		self.value = InMsg
		
	def LogError(self, InMsg: str):
		self.logLv = SFLog.LogType["Error"]
		self.value = InMsg
		
	def GetData(self):
		if not self.value:
			return
		
		if len(self.value) < 1:
			return
		
		SFLog.AddLog(self.logLv, self.value)