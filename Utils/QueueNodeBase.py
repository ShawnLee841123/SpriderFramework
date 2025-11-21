
class SFQueueNodeBase:
	
	id = -1
	value = None
	cbPtr = None

	def __init__(self):
		#   cbPtr   在子类中做具体实现
		self.id = -1
		self.value = None
		
	def __del__(self):
		if self.value:
			del self.value
			self.value = None
		if self.cbPtr:
			self.cbPtr = None
		
	def SetData(self, InId: int, InValue):
		self.id = InId
		self.value = InValue
		
	def GetData(self):
		if not self.cbPtr:
			return self.value
		
		self.cbPtr(self.value)
		return self.value
