from core.execution_session import ExecutionSession

session = ExecutionSession()

print(session.execute("""
x = 10
print(x)
"""))

print(session.execute("""
print(x + 5)
"""))
