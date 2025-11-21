import threading

QueueStatus = {
	"InUse": 0,
	"Relase": 1,
}

class SFSafeQueue():
	#   当前可插入节点索引
	curHeadIndex = -1
	#   当前可移除节点索引
	curEndIndex = -1
	#   数据队列
	nodeList = []
	#   队列最大长度
	maxNode = 1024
	#   写入锁
	headLock = None
	#   当前状态
	state = 1
	
	def __init__(self):
		super().__init__(self)
		self.headNode = None
		self.endNode = None
		self.curHeadIndex = -1
		self.curEndIndex = -1
		self.maxNode = 1024
		self.nodeList = [None for _ in range(self.maxNode)]
		self.headLock = threading.RLock
		
	#   析构函数
	def __del__(self):
		for vp in self.nodeList:
			if not vp:
				continue
			
			del vp
			vp = None
		if self.headNode:
			del self.headNode
		
		if self.endNode:
			del self.endNode
		
	#   添加到队列
	def AddQueue(self, InNode):
		if not self.CheckQueueState():
			return
		
		if not InNode:
			return
		
		with self.headLock:
			if self.curHeadIndex < self.maxNode - 1:
				self.curHeadIndex += 1
			else:
				self.curHeadIndex = 0
			self.nodeList[self.curHeadIndex] = InNode
		
	#   移除出队列
	def PopQueue(self):
		if not self.CheckQueueState():
			return
		
		if not self.nodeList[self.curEndIndex]:
			return
		
		if not hasattr(self.nodeList[self.curEndIndex], 'GetData'):
			self.nodeList[self.curEndIndex] = None
			self.curEndIndex += 1
			return
		
		self.nodeList[self.curEndIndex].GetData()
		self.curEndIndex += 1
		if self.curEndIndex == self.maxNode:
			self.curEndIndex = 0
			
	#   设置队列状态
	def SetQueueState(self, inState: int):
		self.state = inState
		
	#   检测队列状态
	def CheckQueueState(self):
		return self.state == QueueStatus["InUse"]