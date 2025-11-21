import threading
import time
import SFTManager
from Utils import SFQueueBase

SFThreadQueueOpType={"Write":1, "Read":2}

class SFThreadWorkerBase(threading.Thread):
	#   线程ID
	id = -1
	#   线程名称
	name = ""
	#   日志队列id
	logId = 0
	#   写入队列
	writeQueue = {}
	#   读取队列
	readQueue = {}
	#   休眠时间
	interval = 0
	
	def __init__(self, ThreadID: int, Name: str):
		super().__init__(ThreadID)
		self.id = ThreadID
		self.name = Name
		self.AddThreadOperateQueue(SFQueueBase.SFSafeQueue(), "Log", SFThreadQueueOpType["Write"])
	
	def GetThreadOperateName(self, inTag:str, inOpType):
		keyList = None
		if inOpType == SFThreadQueueOpType["Write"]:
			keyList = self.writeQueue.keys()
		elif inOpType == SFThreadQueueOpType["Read"]:
			keyList = self.readQueue.keys()
		else:
			return ""
		
		keyNum = 0
		for key in keyList:
			if inTag == key:
				keyNum += 1
		retName = f"{inTag}:{keyNum}"
		return retName

	def AddThreadOperateQueue(self, inQueue:SFQueueBase.SFSafeQueue, inTag:str, inOpType):
		queueName = self.GetThreadOperateName(inTag, inOpType)
		if inOpType == SFThreadQueueOpType["Write"]:
			self.writeQueue[queueName] = inQueue
		elif inOpType == SFThreadQueueOpType["Read"]:
			self.readQueue[queueName] = inQueue
		
#	def RemoveThreadOperateQueue(selfself, inID):

	def ThreadLoopWork(self):
		pass
		
	def Run(self):
		pass
	