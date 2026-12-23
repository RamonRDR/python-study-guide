backend = {"python", "sql", "git"}
automation = {"python", "testing", "git"}

print("Backend count:", len(backend))
print("Automation count:", len(automation))
print("Python in backend:", "python" in backend)
print("Python in automation:", "python" in automation)

shared = backend & automation
backend_only = backend - automation
automation_only = automation - backend
combined = backend | automation
exclusive = backend ^ automation

print("Shared correct:", shared == {"python", "git"})
print("Backend-only correct:", backend_only == {"sql"})
print("Automation-only correct:", automation_only == {"testing"})
print("Exclusive correct:", exclusive == {"sql", "testing"})
print("Combined count:", len(combined))

backend.add("apis")
automation.discard("testing")
print("APIs in backend:", "apis" in backend)
print("Testing in automation:", "testing" in automation)

backend_copy = backend.copy()
backend_copy.add("linux")
print("Linux in original:", "linux" in backend)
print("Linux in copy:", "linux" in backend_copy)
