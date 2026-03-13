example = [
    {'name': 'Nombre', 'value': 'Quien es Dios'}, 
    {'name': 'Año', 'value': '2025'}, 
    {'name': 'Mes', 'value': '3'}, 
    {'name': 'Codigo', 'value': 'wp5.-0'}
    
]


def parse_form_data(data):
    new_data = {}
    for d in data:
        new_data.update({d["name"]: d["value"]})
    return new_data

if __name__ == "__main__":
    parse_form_data(example)