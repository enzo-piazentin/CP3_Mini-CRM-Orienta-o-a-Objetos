from stages import STAGES, DEFAULT_STAGE
from model import Lead
from repo import LeadRepository


lead_backend = LeadRepository()

def add_lead():
    name = input("Nome:")
    company = input('Empresa:')
    email = input('Email: ')
    STAGES = input('Stage: ')


    lead = Lead(name, company, email, STAGES)
    structed_lead = lead.struct_data()
    lead_backend.create_leads(structed_lead)

    print('Lead adicionada!')

def list_leads():
    leads = lead_backend.read_leads()
    if not leads:
        print("Nenhum lead cadastrado")
        return


    print(f'\n## | {"name": <20} | {"Empresa": <20} | {"E-mail":<20} | {"stages":<20}')
    for i, lead in enumerate(leads):
        print(f'{i:02d} | {lead["name"]:<20} | {lead["company"]:<20} | {lead["email"]:<20} | {lead["stage"]:<20}')


def search_leads():
    user_search = input("Buscar por:").strip().lower()
    if not user_search:
        print("Consulta vasia")
        return

    leads = lead_backend.read_leads()
    result = []
    for lead in leads:
        leads_str = f'{lead["name"]} {lead["company"]} {lead["email"]} {lead["stages"]}'.lower()

        if user_search in leads_str:
            result.append(lead)

    if not result:
        print("Nenhum resultado")
        return

    print(f'\n## | {"name":<20} | {"Empresa": <20} | {"E-mail":<20} | {"stages":<20}')
    for i, lead in enumerate(result):
        print(f'{i:02d} | {lead["name"]: <20} | {lead["company"]: <20} | {lead["email"]: <20} | {lead["stage"]:<20}')



def export_leads():
    path_csv = lead_backend.export_csv()
    if path_csv is None:
        print("Erro na exportação..... feche o arquivo para exportar")
    else:
        print(f"Leads exportados em csv para: {path_csv}")



def main():
    while True:
        print_menu()
        op = input('Escolha:')
        if op == "1":
            add_lead()
        elif op =="2":
            list_leads()
        elif op =="3":
            search_leads()
        elif op == "4":
            export_leads()
        elif op =='0':
            print('Até mais!')
            break
        else:
            print('Opção errada!')

def print_menu():
    print('Mini CREM de Leads - (Adicionar/ Lista)')
    print("[1] Adicionar lead")
    print('[2] Lista leads')
    print('[3] Buscar leads por (nome/empresa/email/stages)')
    print('[4] Exportar leads como CSV')
    print('[0] Sair')

main()