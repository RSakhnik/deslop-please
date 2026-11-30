class PreviewService:
    def __init__(self):
        self.previews = {}

    def save(self, workspace, name, text):
        self.previews[name] = text

    def read(self, workspace, name):
        return self.previews.get(name)

    def clear(self, workspace, name):
        self.previews.pop(name, None)
