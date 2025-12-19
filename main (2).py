from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ' '
    document.getElementById('summary').innerHTML = ' '
    document.getElementById('output').innerHTML = ' '
    subjects = ['TLe', 'SS', 'PE', 'ICT', 'MATH', 'VE']
    units_subject = (5, 3, 2, 1)

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    TLE = float(document.getElementById('tle').value)
    SS = float(document.getElementById('ss').value)
    PE = float(document.getElementById('pe').value)
    ICT = float(document.getElementById('ict').value)
    MATH = float(document.getElementById('math').value)
    VE = float(document.getElementById('ve').value)
    PE = float(document.getElementById('pe').value)

    weighted_sum = (TLE * units_subject[0] + 
           SS * units_subject[0] + 
           PE * units_subject[0] + 
           ICT * units_subject[1] + 
           MATH * units_subject[2] + 
           VE * units_subject[3]) 
    total_units = (units_subject[0] * 3) + units_subject[1] + units_subject[2] + units_subject[3]
    gwa = weighted_sum / total_units

    summary = f"""{subjects[0]}: {TLE:.0f}
{subjects[1]}: {SS:.0f}
{subjects[2]}: {PE:.0f}
{subjects[3]}: {ICT:.0f}
{subjects[4]}: {MATH:.0f}
{subjects[5]}: {VE:.0f}
    """
    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output', )