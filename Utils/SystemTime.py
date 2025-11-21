from datetime import datetime, timezone, timedelta
import time

def GetUTCTime():
	utcTime = datetime.now(timezone.utc)
	return utcTime

def GetUTCTimeString():
	utcTime = GetUTCTime()
	timeStr = utcTime.strftime("%Y-%m-%d %H:%M:%S")
	return timeStr