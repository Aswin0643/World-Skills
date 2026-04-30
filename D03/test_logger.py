import os
import json
from datetime import datetime

class TestResultLogger:
    def __init__(self, filename: str):
        self.filename = filename

        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump([], f)

    def log(self, test_id: str, status: str, duration_ms: int) -> None:
        with open(self.filename, "r") as f:
            data = json.load(f)
        record = {
            "id": test_id,
            "status": status,
            "duration_ms": duration_ms,
            "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        }

        data.append(record)
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)

    def summary(self) -> None:
        with open(self.filename, "r") as f:
            data = json.load(f)
        total = len(data)
        passed = sum(1 for i in data if i["status"] == "pass")
        failed = sum(1 for i in data if i["status"] == "fail")
        avg = sum(i["duration_ms"] for i in data) / total if total > 0 else 0
        print(f"Total: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {failed}")
        print(f"Avg duration: {avg} ms")

if __name__ == "__main__":
    logger = TestResultLogger("results.json")
    logger.log("TC-001", "pass", 342)
    logger.log("TC-002", "fail", 1201)
    logger.log("TC-003", "pass", 88)
    logger.log("TC-004", "pass", 450)
    logger.log("TC-005", "fail", 3002)
    logger.summary()