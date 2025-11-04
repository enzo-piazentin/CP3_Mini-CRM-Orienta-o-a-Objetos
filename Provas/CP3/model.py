from datetime import date

class Lead:
    def __init__(self, name, company, email, stages):
        self.name = name
        self.company = company
        self.email = email
        self.stages = stages
        self.created = date.today().isoformat()

    def struct_data(self):
        """Estrutura e modelo um lead como um dicionário"""
        return{
            'name': self.name,
            "company": self.company,
            "email": self.email,
            "stage": self.stages,
            "created": self.created
        }