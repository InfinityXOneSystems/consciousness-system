import asyncio
from dataclasses import dataclass
from enum import Enum
from typing import Any


class TaskStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    id: str
    name: str
    function: callable
    status: TaskStatus = TaskStatus.PENDING
    result: Any = None
    error: str = None


class ParallelOperatingMap:
    def __init__(self, max_parallel: int = 50):
        self.max_parallel = max_parallel
        self.tasks = {}
        self.status = "INITIALIZED"

    def add_task(self, task_id: str, name: str, func):
        task = Task(id=task_id, name=name, function=func)
        self.tasks[task_id] = task
        return task

    async def execute_task(self, task):
        task.status = TaskStatus.RUNNING
        try:
            if asyncio.iscoroutinefunction(task.function):
                task.result = await task.function()
            else:
                task.result = task.function()
            task.status = TaskStatus.COMPLETED
        except Exception as e:
            task.error = str(e)
            task.status = TaskStatus.FAILED
        return task

    async def execute_all(self):
        self.status = "EXECUTING"
        coroutines = [self.execute_task(t) for t in self.tasks.values()]
        await asyncio.gather(*coroutines)
        self.status = "COMPLETED"
        return {
            "total": len(self.tasks),
            "completed": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.COMPLETED
            ),
            "failed": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.FAILED
            ),
        }


async def sample_task():
    await asyncio.sleep(0.05)
    return "completed"


async def main():
    print("🌌 AETHER PARALLEL OPERATING MAP")
    print("=" * 80)
    pom = ParallelOperatingMap(max_parallel=50)

    for i in range(50):
        pom.add_task(f"task_{i}", f"Task {i}", sample_task)

    print("✅ Added 50 tasks")
    results = await pom.execute_all()
    print(f"✅ Execution complete: {results}")
    print("=" * 80)


asyncio.run(main())
