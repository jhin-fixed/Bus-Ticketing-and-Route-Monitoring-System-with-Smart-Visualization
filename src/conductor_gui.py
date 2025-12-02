import tkinter as tk

class ConductorGUI:
    def __init__(self, controller):
        self.controller = controller
        self.window = tk.Toplevel()
        self.window.title("Conductor Panel")

    def render(self):
        tk.Label(self.window, text="Select Destination:").pack()

        for stop in self.controller.graph.keys():
            tk.Button(
                self.window,
                text=stop,
                command=lambda s=stop: self.on_select_destination(s)
            ).pack()

        tk.Button(self.window, text="Undo", command=self.on_undo).pack()
        tk.Button(self.window, text="Replay", command=self.open_replay_window).pack()

    def on_select_destination(self, dest):
        self.controller.add_passenger(dest)

    def on_undo(self):
        self.controller.undo()

    def open_replay_window(self):
        from replay_gui import ActionReplayGUI
        ActionReplayGUI(self.controller).render()
