from typing import ClassVar

import pytest

from vininfo import ValidationError, Vin
from vininfo.common import Annotatable
from vininfo.dicts import COUNTRIES


def test_validation():

    with pytest.raises(ValidationError):
         Vin('tooshort')

    with pytest.raises(ValidationError):
         Vin('AAAAAAAAAAAAAAAAO')

    with pytest.raises(ValidationError):
         Vin('AAAAAAAAAAAAAAAAO')

    with pytest.raises(ValidationError):
         Vin('1\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n1')

    with pytest.raises(ValidationError):
         Vin('AAAAAAAIAAAAAAAAA')

    with pytest.raises(ValidationError):
         Vin('AAAAAAA:AAAAAAAAA')


@pytest.mark.parametrize(('vin', 'manufacturer', 'country', 'region'), [
    # numbers faked
    ('HXM12345678901234', 'Xiaomi', 'China', 'Asia'),
    ('LSV12345678901234', 'SAIC Volkswagen', 'China', 'Asia'),
    ('DA412345678901234', 'Jeep', 'Egypt', 'Africa'),
])
def test_region(vin, manufacturer, country, region):
    vin = Vin(vin)
    assert vin.manufacturer == manufacturer
    assert vin.country == country
    assert vin.region == region


def test_countries_have_region():
    assert {code for code in COUNTRIES if Vin(f'{code}A12345678901234').region is None} == set()


def test_basic():

    # number faked
    vin = Vin('JSA12345678901234')
    assert vin.manufacturer == 'Suzuki'
    assert not vin.manufacturer_is_small

    # number faked
    assert Vin('TM912345678901234').manufacturer_is_small


def test_checksum():

    assert Vin('1M8GDM9AXKP042788').verify_checksum()

    # letters whose 49 CFR 565.15 values the VIN above does not exercise
    assert Vin('5YJ3E1EAXHF000316').verify_checksum()  # Y E F, from issue #19
    assert Vin('1FALP45V2SF100000').verify_checksum()  # faked: L V F
    assert Vin('1FTYR10L0YTA12345').verify_checksum()  # faked: Y R L
    assert Vin('1FTUZ10L2YTA12345').verify_checksum()  # faked: U Z
    assert Vin('1FTZU10L7YTA12345').verify_checksum()  # faked: Z U

    # faked
    assert not Vin('1M8GDM9AyKP042788').verify_checksum()

    # non strict
    non_strict = Vin('WBA71DC010CH14720')
    assert non_strict.verify_checksum(check_year=False)
    assert not non_strict.verify_checksum()


def test_annotatable():
    class NoAttr(Annotatable):
        annotate_titles: ClassVar = {
            'no_attr': 'NoAttr'
        }
    no_attr = NoAttr()
    assert no_attr.annotate() == {}


def test_unsupported_brand():

    vin = Vin('200BL8EV9AX604020')
    assert vin.manufacturer == 'UnsupportedBrand'
    assert vin.country is None

def test_unsupported_brand_knowing_assembler():

    vin = Vin('95VBL8EV9AX604020')
    assert vin.manufacturer == 'Dafra'
    assert vin.brand.manufacturer == 'UnsupportedBrand'
    assert vin.country == 'Brazil'


def test_merge_wmi():
    from vininfo.utils import merge_wmi

    missing, lines = merge_wmi({'1DTEST': 'Some', '1ETEST': "Other's", '1GTEST': 'Other'})
    assert missing == {'1DTEST', '1ETEST', '1GTEST'}
    assert "    '1DTEST': 'Some'," in lines
    assert "    '1ETEST': 'Other\\'s'," in lines
    assert "    '1GTEST': 'Other'," in lines
    assert lines.index("'1DTEST'") < lines.index("'1GTEST'")


def test_squish_vin():
     assert Vin('KF1SF08WJ8B257338').squish_vin == 'KF1SF08W8B'
     

def test_year_code_unsupported():
    assert Vin('WBY21CF090CU47924').years == []
