from datetime import datetime
import uuid

class Entree:

    def __init__(self):
        self.id = str(uuid.uuid4())
        self.date_creation = datetime.now()