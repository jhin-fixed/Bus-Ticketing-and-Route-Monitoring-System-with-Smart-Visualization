class DataController:
    def __init__(self):
        self.queue = []
        self.stack = []
        self.graph = {
            "Terminal": {"count": 0, "time": 2},
            "Market": {"count": 0, "time": 3},
            "Plaza": {"count": 0, "time": 4},
            "Mall": {"count": 0, "time": 5}
        }
        self.stop_order = ["Terminal", "Market", "Plaza", "Mall"]
        self.current_index = 0

    def add_passenger(self, dest):
        self.queue.append(dest)
        self.stack.append({"type": "issue", "dest": dest})
        self.graph[dest]["count"] += 1

    def undo(self):
        if not self.stack:
            return

        action = self.stack.pop()

        if action["type"] == "issue":
            dest = action["dest"]
            for i in range(len(self.queue) - 1, -1, -1):
                if self.queue[i] == dest:
                    self.queue.pop(i)
                    break
            self.graph[dest]["count"] -= 1

    def get_heatmap_data(self):
        return {stop: self.graph[stop]["count"] for stop in self.graph}

    def get_eta(self):
        total = 0
        for i in range(self.current_index, len(self.stop_order)):
            stop = self.stop_order[i]
            total += self.graph[stop]["time"]
        return total

    def get_passenger_list(self):
        counts = {}
        for dest in self.queue:
            counts[dest] = counts.get(dest, 0) + 1
        return counts

    def get_replay_history(self):
        return self.stack
