
def CheckStringInvalid(InStr: str):
	if InStr is None:
		return False
	
	if len(InStr) < 1:
		return False
		
	return True
	
def SaveSplitStrings(InStr: str, Operator: str):
	if not CheckStringInvalid(InStr):
		return None
	
	if not CheckStringInvalid(Operator):
		return None

	return InStr.split(Operator)
