import QueueNodeBase

OperateType = {"Register":1, "Unregister":2}

class OperateQueueNode(QueueNodeBase.SFQueueNodeBase):
	opType = 0
	opQueue = None
	tId = -1

	def __init__(self):
		super(OperateQueueNode, self).__init__()
		self.opType	= 0
		self.tId = -1
		self.opQueue = None
		
	def __del__(self):
		if self.opQueue:
			self.opQueue = None
		super().__del__(self)
