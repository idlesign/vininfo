import pytest

from vininfo import Vin


def test_nissan():

    vin = Vin('5N1NJ01CXST000001')

    assert f'{vin}'
    assert vin.wmi == '5N1'
    assert vin.manufacturer == 'Nissan'
    assert vin.vds == 'NJ01CX'
    assert vin.vis == 'ST000001'
    assert vin.years_code == 'S'
    assert vin.years == [2025, 1995]
    assert vin.region_code == '5'
    assert vin.region == 'North America'
    assert vin.country_code == '5N'
    assert vin.country == 'United States'
    assert f'{vin.brand}' == 'Nissan (Nissan)'

    details = vin.details
    assert details.model.code == 'J'
    assert details.model.name == 'Maxima'
    assert details.body.code == '1'
    assert details.body.name == ['Sedan', 'Pickup']
    assert details.doors.name == ['2', '4']
    assert details.engine.code == 'N'
    assert details.engine.name == 'VH45DE'
    assert details.plant.code == 'T'
    assert details.plant.name == ['Tochigi', 'Oppama']
    assert details.serial.code == '000001'

    assert vin.verify_checksum()


@pytest.mark.parametrize(('num', 'manufacturer', 'model'), [
    # faked serials; models confirmed by NHTSA vPIC
    ('1N4BU31D6VC000001', 'Nissan', 'Altima'),
    ('1N6DD26S2WC000001', 'Nissan', ['Truck', 'Xterra (00-04)', 'Frontier']),
    ('3N1AB51D13L000001', 'Nissan Mexico', 'Sentra'),
    ('3N8BT3BB2NL000001', 'Nissan Mexico', ['Rogue', 'X-Trail']),  # 2022 Rogue
    ('JN1CA21D0VT000001', 'Nissan / Infiniti', ['Armada', 'Titan', 'Maxima']),
    ('JN8AZ08WX3W000001', 'Nissan / Infiniti', ['300Z', '350Z', 'Murano']),
    ('JN8BT08TX6W000001', 'Nissan / Infiniti', ['Rogue', 'X-Trail']),  # 2006 X-Trail
])
def test_nissan_details_by_wmi(num, manufacturer, model):

    vin = Vin(num)

    assert vin.manufacturer == manufacturer
    assert f'{vin.brand}' == f'Nissan ({manufacturer})'
    assert vin.details.model.name == model
    assert vin.details.serial.code == '000001'
    assert vin.verify_checksum()


@pytest.mark.parametrize('num', [
    # faked serials; door count confirmed by NHTSA vPIC
    'JN8AZ08W07W600001',  # 2007 Murano
    '5N1AN08U05C600001',  # 2005 Xterra
    '5N1AR18U05C700001',  # 2005 Pathfinder
])
def test_nissan_suv_doors(num):

    details = Vin(num).details

    assert details.body.code == '8'
    assert details.body.name == 'Station Wagon'
    assert details.doors.name == '4'
