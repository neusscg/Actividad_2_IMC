# main.py

def calculate_bmi(weight, height):
    """Calcula el BMI si los datos son válidos, si no devuelve None."""
    if weight is None or height is None:
        return None
    try:
        return round(weight / (height ** 2), 2)
    except:
        return None


def classify_bmi(bmi):
    """Clasifica el BMI según los rangos establecidos."""
    if bmi is None:
        return "Missing data"
    if bmi < 18.5:
        return "Bajo peso"
    elif 18.5 <= bmi <= 24.9:
        return "Normal"
    elif 25 <= bmi <= 29.9:
        return "Sobrepeso"
    else:
        return "Obesidad"


def print_patient_info(patient):
    """Imprime la información de un paciente en el formato requerido."""
    print(f"\nPatient {patient.get('id', '-')}:")
    print(f"Name: {patient.get('name', '-')}")
    print(f"Age: {patient.get('age', '-')}")
    print(f"Weight: {str(patient.get('weight', '-')) + ' kg' if patient.get('weight') else '-'}")
    print(f"Height: {str(patient.get('height', '-')) + ' m' if patient.get('height') else '-'}")

    bmi = patient.get("bmi")
    print(f"BMI: {bmi if bmi is not None else 'Missing data'}")
    print(f"Category: {classify_bmi(bmi)}")


def main():
    # Ejemplo de entrada (puedes sustituirlo por input.py)
    patients = [
        {'id': 1, 'name': 'Ana López', 'age': 34, 'weight': 70, 'height': 1.75},
        {'id': 2, 'name': 'Carlos Pérez', 'age': 58, 'height': 1.68},
        {'id': 3, 'name': 'Lucia Martin', 'weight': 60, 'height': 1.60}
    ]

    print(f"Total patients: {len(patients)}")

    for p in patients:
        weight = p.get("weight")
        height = p.get("height")

        bmi = calculate_bmi(weight, height)
        p["bmi"] = bmi

        print_patient_info(p)


if __name__ == "__main__":
    main()