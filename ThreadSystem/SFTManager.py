import SFThreadWorker
import Singleton
import threading

ThreadID = {
	"Log": 0
}

class SFThreadManager(metaclass=Singleton.SingletonMeta):
	tNum = 0
	tPool = []
	tLock = None

	def __init__(self):
		self.tNum = 0
		self.tPool = []
		self.tLock = threading.RLock
	
	def GetThreadByID(self, id: int):
		if id < 0:
			return None
		elif id > self.tNum - 1:
			return None
		
		return self.tPool[id]
	
	def GetThreadByName(self, inName: str):
		if not inName:
			return None
		
		if len(inName):
			return None

		index = ThreadID.get(inName)
		if not index:
			return None
		return self.tPool[index]
	
	def CreateThread(self, inName: str):
		pass